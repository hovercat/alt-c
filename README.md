# smart-copy: Alt+C copies the command out of Claude's answer

Claude answers with a command and an explanation. You only want the command, to paste it into your other terminal. Press **Alt+C**:

```text
user@laptop:~/project$ claude

   #######
   # ### #    Claude Code
  #########   ~/project
   # # # #

> how do I undo my last git commit
  but keep the changes?

  +-------------------------+
  | git reset --soft HEAD~1 |
  +-------------------------+

  Changes stay staged. Use git reset HEAD~1
  to keep them unstaged. If you already
  pushed, this needs a force push afterwards.

> _
```

**Alt+C** has copied `git reset --soft HEAD~1` into your clipboard!

It takes about a second, and nothing gets added to your chat.

## Install

Paste this into Claude Code:

```
/plugin install smart-copy --marketplace hovercat/smart-copy
```

Answer `y`, then press Enter to install it for all your projects.

## How does it know what I want?

Alt+C asks the model you are already chatting with: "Which part of your last message does this person want to paste?" **The whole chat helps it choose, but it only copies from the last message.** It is told to leave out passwords and keys, unless you asked for one.

Each press uses about as much as one more short message to Claude.

## If Alt+C does nothing

- Claude has to answer once before there is something to copy.
- If Claude is asking you a question, answer that first.
- I use it on Linux. Mac and Windows are untested.

To use another key, change `key: 'c'` in `hooks/register.ts`.
