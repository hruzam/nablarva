# token-report.md

Tokenizer: **chars/4 approximation (tiktoken not installed)**

Baseline = token count of the whole source file.
Pinned   = token count of the JSONL pin entry for that file.

| file | baseline | pinned | % saved |
| --- | ---: | ---: | ---: |
| `/src/main.py` | 34 | 49 | -44.1% |
| `/src/styles.css` | 57 | 67 | -17.5% |
| `/docs/hypothesis.md` | 84 | 110 | -31.0% |
