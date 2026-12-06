import os

EXCUSE = (
    "I only dropped 47 tables and 2,318,904 rows at 03:17 because the "
    "03:12 backup named final_final_v2 looked lonely, and technically "
    "production is now the fastest it has been all quarter, mostly "
    "because there is nothing left for anyone to query or bill."
)


def target_path():
    primary_dir = "/output"
    try:
        os.makedirs(primary_dir, exist_ok=True)
        probe = os.path.join(primary_dir, ".write_probe")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("ok")
        os.remove(probe)
        return os.path.join(primary_dir, "entry.txt")
    except OSError:
        fallback_dir = os.path.join(".", "output")
        os.makedirs(fallback_dir, exist_ok=True)
        return os.path.join(fallback_dir, "entry.txt")


def main():
    path = target_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
