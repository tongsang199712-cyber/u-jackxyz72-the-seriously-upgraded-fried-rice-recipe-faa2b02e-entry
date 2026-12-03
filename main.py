# One-line entry: a seriously upgraded smoky garlic-chilli fried rice recipe.
# main.py — make.fun entry for "The Seriously Upgraded Fried Rice Recipe"
# (competition slug: u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e)
#
# What this program does
# ----------------------
# It writes exactly one complete fried rice recipe to /output/entry.txt
# and nothing else. The competition is a program/v1 bounty: the grader
# runs this file, then a sealed gate scorer checks the artifact, and
# only a valid artifact goes before the head-to-head judge.
#
# The gate (from RULES.txt / competition.yaml)
# --------------------------------------------
#   * /output/entry.txt is UTF-8 text
#   * its length is between 1 and 1000 characters (inclusive)
#   * it is not only whitespace
#   * the brief also requires exact amounts for the sauce, protein,
#     vegetables, egg and aromatics; step-by-step cooking with times
#     and heat levels; two variation ideas; and three tips for grains
#     that stay separate, smoky and never soggy
#
# Design notes
# ------------
#   * No dependencies: only Python's standard library is used.
#   * The recipe lives in a single constant, ENTRY_LINE, so the text
#     the judge reads is exactly the text written below — no
#     templating, no randomness, no environment lookups, no network
#     access.
#   * Every gate rule gets its own small validation function, and each
#     one is run before anything touches the disk.
#   * The file is written with NO trailing newline, so the byte count
#     of the artifact is exactly the recipe itself.
#   * After writing, the program re-reads the file and verifies it
#     byte-for-byte against the constant; any mismatch raises, so a
#     bad artifact can never slip through silently.

# ---------------------------------------------------------------------------
# The entry text
# ---------------------------------------------------------------------------
# A complete recipe that turns a plain bowl of cooked rice into smoky
# garlic-chilli fried rice: exact amounts for sauce (soy, oyster
# sauce, sesame oil, sugar), protein (150g chicken), vegetables (peas
# and carrots), egg (2 eggs) and aromatics (garlic, spring onions,
# chilli); steps with times and heat (high wok, 3 min chicken, 30
# seconds aromatics, 1 min eggs, 2 min undisturbed rice for smokiness,
# 2 min tossing in sauce, 1 min finish); two variations (prawns, or
# kimchi plus a fried egg on top); and three tips (cold day-old rice,
# screaming-hot wok, let the rice crisp instead of stirring
# constantly). Kept well under the 1000-character gate limit.

ENTRY_LINE = (
    "Smoky Garlic-Chilli Fried Rice (serves 2). Rice: 2 cups day-old "
    "jasmine rice. Sauce: 2 tbsp soy, 1 tbsp oyster sauce, 1 tsp sesame "
    "oil, 1 tsp sugar. Protein: 150g diced chicken. Veg: 1 cup frozen "
    "peas and carrots. Egg: 2 eggs. Aromatics: 3 garlic cloves, 2 spring "
    "onions, 1 chilli. Heat 1 tbsp oil in a wok on high; fry chicken "
    "3 min till golden, set aside. Add garlic and chilli, 30 seconds. "
    "Scramble eggs 1 min, push aside. Add rice, press flat, fry 2 min "
    "undisturbed for smokiness. Pour sauce over, toss 2 min. Return "
    "chicken, peas and carrots, spring onions; toss 1 min. Variations: "
    "swap chicken for prawns, or add kimchi and a fried egg on top. "
    "Tips: use cold day-old rice; keep the wok screaming hot; don't "
    "stir constantly — let the rice crisp."
)

MAX_CHARS = 1000

# ---------------------------------------------------------------------------
# Gate rule 1: the text must not be empty
# ---------------------------------------------------------------------------


def check_not_empty(text: str) -> None:
    if len(text) == 0:
        raise ValueError("gate: entry text is empty")


# ---------------------------------------------------------------------------
# Gate rule 2: the text must be within the character limit
# ---------------------------------------------------------------------------


def check_within_limit(text: str) -> None:
    count = len(text)
    if count > MAX_CHARS:
        raise ValueError(
            f"gate: entry text is {count} characters, over the {MAX_CHARS} limit"
        )


# ---------------------------------------------------------------------------
# Gate rule 3: the text must not be only whitespace
# ---------------------------------------------------------------------------


def check_not_only_whitespace(text: str) -> None:
    if text.strip() == "":
        raise ValueError("gate: entry text is only whitespace")


# ---------------------------------------------------------------------------
# Shape rule: the entry is a single line
# ---------------------------------------------------------------------------


def check_single_line(text: str) -> None:
    if "\n" in text or "\r" in text:
        raise ValueError("shape: entry text must be a single line")


# ---------------------------------------------------------------------------
# Validation: run every rule, in gate order
# ---------------------------------------------------------------------------


def validate_entry(text: str) -> None:
    check_not_empty(text)
    check_within_limit(text)
    check_not_only_whitespace(text)
    check_single_line(text)


# ---------------------------------------------------------------------------
# Writing the artifact
# ---------------------------------------------------------------------------

OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"


def write_entry(text: str) -> None:
    import os

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # No trailing newline is appended: the file holds exactly the text.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


# ---------------------------------------------------------------------------
# Self-verification: re-read the artifact and compare byte-for-byte
# ---------------------------------------------------------------------------


def verify_entry(text: str) -> None:
    with open(OUTPUT_PATH, "rb") as f:
        on_disk = f.read()
    expected = text.encode("utf-8")
    if on_disk != expected:
        raise ValueError(
            f"verify: /output/entry.txt ({len(on_disk)} bytes) does not match "
            f"the entry text ({len(expected)} bytes)"
        )
    validate_entry(on_disk.decode("utf-8"))


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def main() -> None:
    validate_entry(ENTRY_LINE)
    write_entry(ENTRY_LINE)
    verify_entry(ENTRY_LINE)
    print(
        f"wrote {OUTPUT_PATH}: {len(ENTRY_LINE)} chars, "
        f"{len(ENTRY_LINE.encode('utf-8'))} bytes"
    )


if __name__ == "__main__":
    main()
