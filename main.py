import os

ENTRY = (
    "Sorry I'm late: my cat's asleep on both my shoes, warm as toast, "
    "and every reach down earns one opened eye, like a landlord "
    "collecting rent. Still negotiating."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
