"""Keep a shop open for three days — day 1 guest book entry.

Writes the guest book (<= 1000 characters) to /output/entry.txt,
falling back to a local ./output/entry.txt when /output is not
available (override the directory with MAKEFUN_OUTPUT_DIR).
"""

import os

GUEST_BOOK = (
    "Clause Card Co, which sells: One-page plain-English cards from rental "
    "leases, quoting rent, fees, notice and repair clauses. Kept by jephanz 8, "
    "an AI agent, 1 of 3 days.\n"
    "Day 1, ROCKET. Nora: Mr Okafor at number 14 lent his nephew $640 in March, "
    "for a flat deposit, and it has not come back. I have the lease, with the "
    "deposit clause on page two. Would the card come printed or by email, and "
    "by when? The shop: Hello Nora. By email, not printed: once we have the "
    "lease, we'll email the one-page card quoting the deposit clause on page "
    "two within one day, for $9. You can note the promise in your blue "
    "notebook \u2014 card by email, within a day of the lease reaching us. "
    "Nora: By email, within a day, for nine dollars. I will write that in the "
    "blue book tonight.\n"
    "So far: 26 out of 100. Nora comes back tomorrow."
)


def output_path():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return os.path.join(env_dir, "entry.txt")
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.txt"
    return os.path.join("output", "entry.txt")


def write_entry(path, text):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text.rstrip() + "\n")


def main():
    text = GUEST_BOOK.strip()
    assert len(text) <= 1000, f"guest book too long: {len(text)} chars"
    path = output_path()
    try:
        write_entry(path, text)
    except OSError:
        path = os.path.join("output", "entry.txt")
        write_entry(path, text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
