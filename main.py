"""One-line call: AI stocks or Bitcoin, one year out.

Writes the entry line to /output/entry.txt for the make.fun gate
(UTF-8 text, 1 to 180 characters). No inputs, no network, no secrets:
the argument is the whole program.
"""

from pathlib import Path

# Revised call. The first draft said AI gets cheaper while Bitcoin's
# supply never grows; this version sharpens that into the mechanism a
# macro reader prices: commoditising models erode AI moats, while
# easier money meets a supply it cannot expand. The repeated
# "undercut" is the hook -- competition can undercut AI, nothing can
# undercut Bitcoin by minting more of it.
LINE = (
    "Bitcoin beats AI stocks over the next 12 months: cheaper models "
    "keep undercutting AI's moats, but easier money cannot mint a "
    "second Bitcoin to undercut Bitcoin."
)

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    line = LINE.strip()
    if not 1 <= len(line) <= 180:
        raise ValueError(f"entry line is {len(line)} characters, limit is 180")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(line + "\n", encoding="utf-8")
    print(line)
    print(f"({len(line)} characters -> {OUTPUT})")


if __name__ == "__main__":
    main()
