# smart-copy: one key to copy the right part of Claude's answer

You ask Claude Code how to list files by size. You get two paragraphs and, in the middle, `ls -lhS`. Press **Alt+C** and only that command is in your clipboard. Nothing highlighted, no mouse.

| Claude just wrote | Alt+C copies |
| --- | --- |
| An explanation with a command in it | `ls -lh` |
| A text to Bob, with comments around it | `Hey Bob, dinner's at 8.` |
| Small talk | the whole message |

It takes about a second, and nothing gets added to your chat.

## Install

Paste this into Claude Code:

```
/plugin install smart-copy --marketplace hovercat/smart-copy
```

Answer `y`, then press Enter to install it for all your projects.

## How does it know what I want?

Alt+C asks the model you are already chatting with: "Which part of your last message does this person want to paste?" **The whole chat helps it choose, but it only copies from the last message.** It is told to leave out passwords and keys, unless you asked for one.

Each press sends one extra request, which counts toward your Claude usage.

## If Alt+C does nothing

- Claude has to answer once before there is something to copy.
- If Claude is asking you a question, answer that first.
- I use it on Linux. Mac and Windows are untested.

To use another key, change `key: 'c'` in `hooks/register.ts`.
