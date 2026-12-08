"""
measure_tokens.py — token-cost comparison: whole file vs pin entry
Experiment : experiments/editor-pin-sublime/
Hypothesis : H5 — editor line-pin → agent context wire

Tokenizer proxy (documented):
  - Tries to import tiktoken (cl100k_base encoder).
  - If unavailable, falls back to len(text) // 4  (chars-per-token approximation).
  The active proxy is stated in the generated report.

Runs deterministically: same source inputs → identical token-report.md.
"""

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import pin_core

# ── tokenizer proxy ────────────────────────────────────────────────────────────

try:
    import tiktoken
    _enc = tiktoken.get_encoding("cl100k_base")
    def count_tokens(text: str) -> int:
        return len(_enc.encode(text))
    TOKENIZER_LABEL = "tiktoken cl100k_base"
except ImportError:
    def count_tokens(text: str) -> int:
        return len(text) // 4
    TOKENIZER_LABEL = "chars/4 approximation (tiktoken not installed)"


# ── sample pins ────────────────────────────────────────────────────────────────
# Each sample is (label, file_path, text, line_idx, context_lines).
# Texts are inline so the script is self-contained and deterministic.

_SAMPLE_A_TEXT = """\
import os
import sys

def main():
    # entry point
    print("hello world")
    return 0

if __name__ == "__main__":
    sys.exit(main())
"""

_SAMPLE_B_TEXT = """\
.container {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: space-between;
    padding: 1rem;
    margin: 0 auto;
    max-width: 960px;
    background: #fff;
    border-radius: 4px;
}
"""

_SAMPLE_C_TEXT = """\
# Hypothesis H5 — editor line-pin → agent context wire
#
# Statement: a Sublime Text command can write a structured pin (file, line, snippet)
# to an append-only JSONL store that an agent reads without clipboard or MCP.
#
# Prediction: round-trip latency < 100 ms; token cost < 5 % of full file.
# Reality check: pending experiment run.
"""

SAMPLES = [
    ("sample_a_python",  "/src/main.py",        _SAMPLE_A_TEXT,  5, 3),
    ("sample_b_css",     "/src/styles.css",      _SAMPLE_B_TEXT,  4, 3),
    ("sample_c_markdown","/docs/hypothesis.md",  _SAMPLE_C_TEXT,  3, 3),
]


# ── measure ────────────────────────────────────────────────────────────────────

def measure(label, file_path, text, line_idx, context_lines):
    pin      = pin_core.build_pin(file_path, text, line_idx, context_lines)
    jsonl    = pin_core.serialize_jsonl(pin, "measure", "2026-07-16T00:00:00Z")

    baseline = count_tokens(text)
    pinned   = count_tokens(jsonl)
    saved_pct = round((1 - pinned / baseline) * 100, 1) if baseline else 0.0

    return {
        "label":    label,
        "file":     file_path,
        "baseline": baseline,
        "pinned":   pinned,
        "saved_pct": saved_pct,
    }


# ── report ─────────────────────────────────────────────────────────────────────

def build_report(rows):
    lines = [
        "# token-report.md",
        "",
        f"Tokenizer: **{TOKENIZER_LABEL}**",
        "",
        "Baseline = token count of the whole source file.",
        "Pinned   = token count of the JSONL pin entry for that file.",
        "",
        "| file | baseline | pinned | % saved |",
        "| --- | ---: | ---: | ---: |",
    ]
    for r in rows:
        lines.append(
            f"| `{r['file']}` | {r['baseline']} | {r['pinned']} | {r['saved_pct']}% |"
        )
    lines.append("")
    return "\n".join(lines)


def main():
    rows = [measure(*s) for s in SAMPLES]
    report = build_report(rows)

    out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "token-report.md")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(report)

    print(f"token-report.md written ({len(rows)} samples, tokenizer: {TOKENIZER_LABEL})")
    print(report)


if __name__ == "__main__":
    main()
