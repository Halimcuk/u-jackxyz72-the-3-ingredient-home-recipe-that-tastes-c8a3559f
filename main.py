"""Write the one line recipe entry to the output directory."""

import os

ENTRY = "Whisk 500g cream cheese, 4 eggs, 120g sugar. Bake at 240°C for 28 min until bronzed and trembling, chill 4 hours: molten San Sebastian cheesecake, $12 a slice."


def main() -> None:
    # The harness reads /output/entry.txt; the env override is for local tests.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
