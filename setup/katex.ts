import { defineKatexSetup } from '@slidev/types'

export default defineKatexSetup(() => ({
  trust: (ctx: { command: string }) => ctx.command === '\\htmlClass', // only this, nothing else
  strict: false,
  macros: {
    '\\R': '\\mathbb{R}',
    '\\L': '\\mathcal{L}',
    '\\G': '\\mathcal{G}',
    '\\E': '\\mathcal{E}',
    '\\dd': '\\mathrm{d}',
  },
}))
