"""Bleu from the Kitchen Counter: a 30g, 20% inspired-by perfume spray.

Pyramid: lemon and mint on top, grapefruit and ginger in the heart,
cedarwood, sandalwood and incense anchoring the base. The oils add up
to 6.0g in 24.0g perfumer alcohol, so the finished spray is 30.0g.

Writes the final recipe text to entry.txt in $MAKEFUN_OUTPUT_DIR.
Standard library only, so it runs in a clean grader environment.
"""

import os

RECIPE = "Bleu from the Kitchen Counter, 30g spray (20% scent). You need a 0.01g scale, a dark glass bottle, essential oils and 24.0g perfumer alcohol. Top: lemon 1.5g, mint 0.3g. Heart: grapefruit 1.2g, ginger 0.6g. Base: cedarwood 1.1g, sandalwood 0.9g, incense 0.4g. Oils total 6.0g; 6.0+24.0=30.0g. Put the base oils in the bottle, add the heart, then the top, then the alcohol. Cap and roll gently for 1 minute. Store dark and cool for 14 days, shaking once a day, then rest 2 days before spraying. It opens bright and cool, turns spicy-citrus, and dries to smooth cedar, sandalwood and a wisp of incense. Patch test first: dab one spray on your inner elbow, wait 24 hours, and do not use if it itches or reddens; keep off broken skin and out of eyes."


def main():
    # The grader reads entry.txt from $MAKEFUN_OUTPUT_DIR (default /output).
    path = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
