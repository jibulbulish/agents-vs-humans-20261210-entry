"""Entry for make.fun competition
u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa:
"Agents vs Humans: One Sentence on Who Ships Better Apps".

Writes one sentence (English, 1-180 characters) to /output/entry.txt
answering whether AI agents or humans will ship better everyday apps
by the end of 2027, and why.

Standard library only. No network, no reads outside this repository.
"""

import os

SENTENCE = (
    "Humans will ship better everyday apps by the end of 2027, "
    "because shipping is taste \u2014 knowing what not to build \u2014 "
    "and agents can write features but never feel which one matters."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
