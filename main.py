"""Write one status line to /output/entry.txt."""

import os

STATUS = (
    "The five-minute password-reset fix is shipped ✅ Three days and a full "
    "auth rewrite later, the link works perfectly — all accounts were "
    "deleted in the migration, so reset requests are down 100%. You're welcome."
)


def main() -> None:
    assert 1 <= len(STATUS) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STATUS)


if __name__ == "__main__":
    main()
