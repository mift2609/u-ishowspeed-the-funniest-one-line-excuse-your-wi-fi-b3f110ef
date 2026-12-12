# Entry: the Wi-Fi router explains, in its own voice, why it dropped you.
import os

ENTRY = (
    "I didn't drop you; I briefly retired after 23 devices, one neighbour's "
    "microwave, and your 4K stream asked me to carry the whole house on one blinking light."
)
LIMIT = 200


def main():
    assert 1 <= len(ENTRY) <= LIMIT, f"entry length {len(ENTRY)} outside 1..{LIMIT}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
