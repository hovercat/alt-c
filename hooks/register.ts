import type { EngineInterface, Register } from 'claude-code'

const NOTHING = 'NOTHING_TO_COPY'

const PROMPT = `The user pressed the "smart copy" shortcut. Your whole reply goes straight into their clipboard.
Copy only from your latest message, the last one you sent the user. Never copy text from anything earlier.
Use the earlier conversation only to understand which part of that latest message they want to paste elsewhere:
usually a message, command, snippet, link or code in it that was written for them to use.
If no part stands out, reply with that whole latest message.
Reply with exactly that text, verbatim: no introduction, no quote marks, no Markdown quoting or code fence around it.
Never copy passwords, keys or tokens unless they asked to copy one.
If there is nothing you may copy, reply with only ${NOTHING}.`

let isRunning = false

// The fork reads the conversation but adds nothing to it.
export async function smartCopy($: EngineInterface) {
  $.ui.status('Smart copy: thinking…')
  const reply = await $.model.fork({ prompt: PROMPT, effort: 'low' })
  if (!reply.isAnswered) return `Smart copy failed: ${reply.reason}`

  const text = reply.text.trim()
  if (text === NOTHING) return 'Smart copy: found nothing to copy'

  const copied = await $.ui.copy({ text })
  if (!copied.isCopied) return `Smart copy failed: ${copied.reason}`
  const preview = text.replace(/\s+/g, ' ')
  return `Copied: ${preview.length > 60 ? `${preview.slice(0, 60)}…` : preview}`
}

export const register: Register = on => {
  on('ui.key', { component: 'Prompt', key: 'c', meta: true }, $ => {
    if (!isRunning) {
      isRunning = true
      // Not awaited: a key hook has 50 ms, the model needs seconds.
      void smartCopy($)
        .catch(error => `Smart copy failed: ${error}`)
        .then(message => {
          isRunning = false
          $.ui.status(undefined)
          $.ui.toast(message)
        })
    }
    return {}
  })
}
