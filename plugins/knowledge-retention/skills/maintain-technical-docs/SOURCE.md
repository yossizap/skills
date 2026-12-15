# Source and adaptations

Custom personal workflow generalized for reusable engineering tasks. Example applications include knowledge retention. No personal repository dependency is required.

The scoped bidirectional documentation check was informed by [docs-sync](https://github.com/openai/openai-agents-python/blob/main/.agents/skills/docs-sync/SKILL.md).

The editorial checks adapt the [Trail of Bits curated Humanizer](https://github.com/trailofbits/skills-curated/tree/main/plugins/humanizer) to factual engineering writing. Python docstring guidance draws on [PEP 257](https://peps.python.org/pep-0257/).

## Offline Vale rules

The bundled [wordiness suggestions](vale/styles/Engineering/Wordiness.yml) adapt a small subset of [Microsoft.Wordiness](https://github.com/vale-cli/Microsoft/blob/85090e8e628b4a9a4f74bab07303837af52cd155/Microsoft/Wordiness.yml). The [terminology suggestions](vale/styles/Engineering/Terms.yml) adapt email and Wi-Fi spelling from [Google.WordListCase](https://github.com/vale-cli/Google/blob/ec1d265d724fc54803b90b88a7b62cfc08a2163e/Google/WordListCase.yml) and add project names. Both upstream styles carry the same [MIT notice](vale/LICENSE). These are community implementations of the writing guides. The filler rule is local. Repetition uses Vale's built-in check.
