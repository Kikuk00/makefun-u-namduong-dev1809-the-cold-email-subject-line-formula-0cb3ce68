"""The Cold-Email Subject Line Formula — editor pass.

Judge order: on-subject (formula + filled example, under 40 words) >
practicality > specificity > reusability > craft (example follows the
formula exactly). Editor changes vs the 234-char draft: dropped the
wasted "Swap five slots..." tail and spent those words inside the
formula/example instead — a [company] slot for specificity, a causal
metric (onboarding emails in spam -> trial-to-paid, replacing the
mismatched spam -> churn), and a low-friction "2-minute teardown, no
pitch" ask mirrored in both lines so the example still follows the
formula slot-for-slot. Repair pass: [result] renamed [metric] so the
slot demands a number, "hit spam" frees a word for "just 21 days".
Six obvious slots swap per prospect without rewriting. 270 chars
(gate 1-280), 39 words (brief: under 40 total).
"""

import os

ENTRY = (
    "Formula: [Name], [company]'s [leak]: [peer] fixed theirs, "
    "[metric] in [days]. Want the 2-minute teardown, no pitch?\n"
    "Example: Maya, Loopwork's onboarding emails hit spam: "
    "Notion fixed theirs, lifted trial-to-paid 18% in just 21 days. "
    "Want the 2-minute teardown, no pitch?"
)

assert len(ENTRY) == 270, len(ENTRY)
assert len(ENTRY.split()) == 39, len(ENTRY.split())
assert 1 <= len(ENTRY) <= 280
assert len(ENTRY.split()) < 40
assert ENTRY.count("[") == 6  # name, company, leak, peer, metric, days


def main() -> None:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
