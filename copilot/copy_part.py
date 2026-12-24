#!/usr/bin/env -S uv run --quiet --script
# /// script
# requires-python = ">=3.12"
# dependencies = ["github-copilot-sdk>=1.0.35"]
# ///
"""Alt+C in Copilot: puts what the user most likely wants to paste into the clipboard. Nothing is added to the chat."""

import asyncio
import json
import os
import pathlib
import shutil
import subprocess
import tempfile

SHARED = pathlib.Path(os.environ["COPILOT_ALT"])  # see copilot_keys.py
MODEL = "gpt-6-luna"
CLIPBOARDS = (["wl-copy"], ["xclip", "-selection", "clipboard"], ["pbcopy"])
NOTHING = "NOTHING_TO_COPY"
PROMPT = f"""The user pressed the ALT-C shortcut. Your whole reply goes straight into their clipboard.
Copy only from `latest_message`, the last one they got from their assistant. Never copy text from anything earlier.
Use `earlier` only to understand which part of the latest message they want to paste elsewhere:
usually a message, command, snippet, link or code in it that was written for them to use.
A command, link or snippet inside a sentence is such a part too: then copy only it, not the sentence around it. If there
are several, take the one that does what they asked for.
Only if there is no such part, for example in small talk or an explanation, reply with that whole latest message.
Reply with exactly that text, verbatim: no introduction, no quote marks, no Markdown quoting or code fence around it.
Never copy passwords, keys or tokens unless they asked to copy one.
If there is nothing you may copy, reply with only {NOTHING}."""


def say(text):
    fresh = SHARED / "message.new"
    fresh.write_text(text)
    fresh.replace(SHARED / "message")


def messages(status):
    """What was said in the open chat, as (speaker, text)."""
    said = []
    for line in (pathlib.Path(status["transcript_path"]) / "events.jsonl").read_text().splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:  # the last line may be half written
            continue
        data = event.get("data", {})
        if event["type"] in ("user.message", "assistant.message") and data.get("content") and not (event.get("agentId") or data.get("parentToolCallId")):
            said.append((event["type"].split(".")[0], data["content"]))
    return said


async def copy(status):
    from copilot import CopilotClient

    os.environ.pop("COPILOT_CLI_PATH", None)  # the SDK only gets along with the runtime it brings itself
    said = messages(status)
    latest = next((i for i in reversed(range(len(said))) if said[i][0] == "assistant"), None)
    if latest is None:
        return "Nothing to copy yet"
    say("thinking…")
    whole = said[latest][1]
    asked = json.dumps({"earlier": [{who: text[-2000:]} for who, text in said[max(0, latest - 8):latest]], "latest_message": whole}, ensure_ascii=False)
    async with CopilotClient(working_directory=tempfile.mkdtemp()) as copilot:
        session = await copilot.create_session(model=MODEL, available_tools=[], system_message={"mode": "replace", "content": PROMPT})
        reply = await session.send_and_wait(asked, timeout=40)
        await copilot.delete_session(session.session_id)  # not a chat of the user
    text = reply.data.content.strip() if reply else ""
    if text == NOTHING or not text:
        return "Found nothing to copy"
    if text not in whole:  # it must be word for word
        text = whole
    program = next((p for p in CLIPBOARDS if shutil.which(p[0])), None)
    if not program:
        return "Copy failed: install wl-clipboard or xclip"
    subprocess.run(program, input=text.encode(), check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    preview = " ".join(text.split())
    return "Copied: " + (preview[:60] + "…" if len(preview) > 60 else preview)


async def main():
    file = SHARED / "status.json"
    if not file.exists():
        return "Copilot is still starting"
    return await copy(json.loads(file.read_text()))


if __name__ == "__main__":
    try:
        say(asyncio.run(main()))
    except Exception as error:
        say(f"Copy failed: {error!r}"[:150])
        raise
