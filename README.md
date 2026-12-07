# AI Keyword Extractor

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![AI](https://img.shields.io/badge/AI-Machine%20Learning-orange)

Extract the most important keywords from any text using TF-IDF (term frequency × inverse document frequency), implemented from scratch with no external libraries.

## Features

- TF-IDF scoring implemented from scratch
- Stop-word removal and tokenisation
- Sentence-level document splitting so IDF works on a single text
- Configurable number of top keywords

## How to Run

```bash
python3 ai_keyword_extractor.py
python3 ai_keyword_extractor.py --text "Your text here" --top 5
```

No extra packages are needed — Python 3.8+ standard library only. No API keys required.

## Example Output

```
AI Keyword Extractor (TF-IDF)
  machine: 2.0
  learning: 2.0
  patterns: 2.0
  data: 2.0
  models: 1.405
  learn: 1.405
  science: 1.405
  uses: 1.405
```

## Author

**Shabd Vyas** — Junior AI Engineer

- GitHub: [github.com/shabdvyas](https://github.com/shabdvyas)
- Portfolio: [shabdvyas.in](https://shabdvyas.in)
