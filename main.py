"""Write the one-line grilled cheese recipe to /output/entry.txt.

Pure standard library, deterministic, no network.
"""

import os

LINE = (
    "Mayo two ½-inch sourdough slices edge to edge, layer 60g grated "
    "Gruyère and 40g sharp cheddar, cook low 3min a side, stand on each "
    "edge 20sec, rest 1min till every wall shatters."
)


def main():
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    assert LINE == LINE.strip()
    assert LINE.endswith(".")
    assert LINE.count(".") == 1
    assert LINE.isprintable()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
