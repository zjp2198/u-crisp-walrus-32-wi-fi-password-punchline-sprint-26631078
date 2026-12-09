"""Wi-Fi Password Punchline Sprint — writes one killer line of comedy about Wi-Fi passwords."""

# Gate: /output/entry.txt must be UTF-8 text of 1-140 characters, not only whitespace.
import os

JOKE = "Our Wi-Fi password is taped under the router, so the only person who's never had it is the one paying for the internet."

# The gate is checked here too, so a bad line fails loudly instead of silently.
assert 1 <= len(JOKE) <= 140 and JOKE.strip(), "entry must be 1-140 non-blank characters"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)
    # No trailing newline: the file holds exactly the joke, nothing more.
    print(f"Wrote {len(JOKE)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
