# smart-copy: one key to copy the right part of Claude's answer

Claude answers with a command and an explanation. You only want the command, to paste it into your other terminal. Press **Alt+C**:

```
> how do I undo my last git commit but keep the changes?

● git reset --soft HEAD~1

  Changes stay staged. Use git reset HEAD~1 to keep them unstaged.
  If you already pushed, this needs a force push afterwards.

  Alt+C → Copied: git reset --soft HEAD~1
```

Two commands in the answer, and you get the one you asked for. No mouse, no highlighting.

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
