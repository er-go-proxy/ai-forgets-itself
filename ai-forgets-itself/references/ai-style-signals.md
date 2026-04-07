# AI-Style Signals

Treat these signals as soft heuristics, not hard bans. A single phrase rarely matters; clustered patterns are what create an "AI-flavored" paragraph.

## Use This Reference For

- `de-ai` mode
- `hybrid` mode
- final checks on any paragraph that feels overly smooth, generic, or ceremonial

## High-Risk Signal Families

### 1. Overused transitions and sequencing

Common English examples:
- `additionally`
- `moreover`
- `furthermore`
- `notably`
- `however`
- `ultimately`

Common Chinese examples:
- `此外`
- `进一步而言`
- `与此同时`
- `值得注意的是`
- `总的来说`
- `综上所述`

Use them sparingly. When several sentences begin with transitions, the paragraph often sounds templated.

### 2. Inflated evaluative adjectives and adverbs

Common English examples:
- `crucial`
- `comprehensive`
- `remarkable`
- `innovative`
- `nuanced`
- `transformative`

Common Chinese examples:
- `至关重要`
- `全面`
- `深刻`
- `显著`
- `创新性`
- `多维度`

Prefer scoped judgments such as "more convincing here" or "better explains this part."

### 3. Stock academic verbs

Common English examples:
- `delve`
- `underscore`
- `highlight`
- `enhance`
- `utilize`
- `leverage`
- `facilitate`

Common Chinese examples:
- `深入探讨`
- `凸显`
- `强调`
- `提升`
- `赋能`
- `利用`
- `推动`

Replace these with concrete actions. Say what is being compared, explained, limited, or changed.

### 4. Formulaic openings

Common Chinese examples:
- `随着……不断发展`
- `在……背景下`
- `伴随着……`
- `当前学界普遍认为`

Common English examples:
- `In the context of`
- `Against the backdrop of`
- `This study aims to`

Start closer to the actual claim whenever possible.

### 5. Summary without analysis

Warning signs:
- the paragraph restates importance but never explains why
- claims are broad while evidence stays vague
- every sentence sounds polished, but no sentence does real argumentative work

Corrective move:
- convert "importance" into "mechanism, condition, comparison, or limit"

### 6. Over-symmetry

Warning signs:
- sentence lengths are unusually even
- many sentences share the same opening shape
- repeated `not only... but also...` or `既……又……`

Human academic writing still benefits from discipline, but it usually has mild variation in rhythm.

## Preferred Rewrite Moves

- Replace "具有重要意义" with the specific effect, value, or consequence.
- Replace "值得注意的是" with the actual point.
- Replace "综上所述" with either no sentence or a narrower conclusion.
- Replace "进一步提升" with a concrete operation, comparison, or analytical gain.
- Replace stacked praise words with one precise judgment.

## Research Basis

- A 2025 *Science Advances* analysis of more than 15 million PubMed abstracts reported excess use of certain style words in LLM-assisted biomedical writing, including words like `additionally`, `notably`, `crucial`, `comprehensive`, `delve`, `underscore`, `highlight`, `enhance`, `utilize`, and `leverage`.
  - Source: [PubMed record](https://pubmed.ncbi.nlm.nih.gov/40601754/)
  - Word list: [berenslab/llm-excess-vocab](https://github.com/berenslab/llm-excess-vocab)
- Detector studies also show high false-positive rates and bias, especially against non-native English writers. Therefore, revise toward authorial specificity instead of trying to satisfy any one detector.
  - Source: [GPT detectors are biased against non-native English writers](https://pmc.ncbi.nlm.nih.gov/articles/PMC10382961/)
  - Source: [Testing of detection tools for AI-generated text](https://edintegrity.biomedcentral.com/articles/10.1007/s40979-023-00146-z)
