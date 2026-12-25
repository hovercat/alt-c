# The alternative CTRL-C: ALT-C - a plugin for Claude and Copilot that copy/pastes what's right

[![tests](https://github.com/hovercat/alt-c/actions/workflows/test.yml/badge.svg)](https://github.com/hovercat/alt-c/actions/workflows/test.yml) [![safety](https://github.com/hovercat/alt-c/actions/workflows/safety.yml/badge.svg)](https://github.com/hovercat/alt-c/actions/workflows/safety.yml) [![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/hovercat/alt-c/badge)](https://scorecard.dev/viewer/?uri=github.com/hovercat/alt-c)

**Ctrl+C** in Claude or Copilot should know what you want to copy, right?


```text
user@laptop:~/project$ claude

  .--[_]--.
  |  ---  |   Claude Code
  |  ---  |   ~/project
  '-------'

> how do I undo my last git commit
  but keep the changes?

  +-------------------------+
  | git reset --soft HEAD~1 |
  +-------------------------+

  Changes stay staged. Use git reset HEAD~1
  to keep them unstaged. If you already
  pushed, this needs a force push afterwards.

> _   -._.- here the user presses alt+c -._.-
  alt-c: Copied: git reset --soft HEAD~1
```

It takes about a second in Claude and 5 to 9 in Copilot, and nothing gets added to your chat.

> [!IMPORTANT]
> **From here on, everything is written by AI, the code too.** It was made with lots of care, using Claude Opus 5.6 and [reply-alt](https://github.com/hovercat/reply-alt).

## Install

### Claude Code

Paste this into Claude Code:

```
/plugin install alt-c --marketplace hovercat/alt-c
```

Answer `y`, then press Enter to install it for all your projects.

### GitHub Copilot CLI

Run this in your terminal:

```
copilot plugin marketplace add hovercat/alt-c
copilot plugin install alt-c@alt-c
python3 ~/.copilot/installed-plugins/alt-c/alt-c/copilot/copilot_keys.py install
```

Copilot's keys can't be changed. So the last line puts a small program in front of `copilot` that catches Alt+C and passes everything else on. It also sets Copilot's status line, which shows what the key did. You need [uv](https://docs.astral.sh/uv/).

## How does it know what I want?

Alt+C asks a model: "Which part of your last message does this person want to paste?" **The chat helps it choose, but it only copies from the last message.** It is told to leave out passwords and keys, unless you asked for one.

- **In Claude Code** it's the model you are already chatting with, and it knows the whole chat. Each press uses about as much as one more short message.
- **In Copilot** it's GPT-6 Luna, and it knows the last few messages.

## If Alt+C does nothing

- There has to be an answer in the chat before there is something to copy.
- If Claude is asking you a question, answer that first.
- I use it on Linux. Mac and Windows are untested.

To use another key, change `key: 'c'` in `hooks/register.ts`, or `"c"` in `copilot/mod.json` for Copilot.

## Is it safe?

- **It reads** your chat, and only when you press Alt+C.
- **It sends** the chat to Claude in Claude Code, or the last few messages to GitHub Copilot in Copilot. Nowhere else.
- **It changes** your clipboard. In Copilot, its installer also puts the small program in front of `copilot` and sets the status line.

On every change, GitHub runs the tests, looks for passwords and keys in all commits, and checks the code for known kinds of security holes. The badges at the top show the result. The [OpenSSF Scorecard](https://scorecard.dev) is an outside check: it rates from 0 to 10 how carefully a project is run. None of this is a guarantee, so feel free to read the code. Found a hole? See [SECURITY.md](SECURITY.md).

## License

[CC BY 4.0](LICENSE): use, change and share it, also commercially, as long as you credit hovercat.
