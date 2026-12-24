import { expect, test } from 'claude-code/testing'
import { altC } from './register'

for (const [name, answer, copies, message] of [
  ['copies the answer', { isAnswered: true, text: 'yo bob\n' }, ['yo bob'], 'Copied: yo bob'],
  ['copies nothing when nothing fits', { isAnswered: true, text: 'NOTHING_TO_COPY' }, [], 'Found nothing to copy'],
  ['says why it failed', { isAnswered: false, reason: 'nothing-to-fork' }, [], 'Copy failed: nothing-to-fork'],
] as const) {
  test(name, async () => {
    const copied: string[] = []
    const fake = {
      model: { fork: async () => answer },
      ui: {
        status: () => {},
        copy: async ({ text }: { text: string }) => {
          copied.push(text)
          return { isCopied: true }
        },
      },
    }
    expect(await altC(fake as never)).toBe(message)
    expect(copied).toEqual([...copies])
  })
}
