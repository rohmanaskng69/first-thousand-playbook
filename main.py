# first-thousand-playbook — entry program (fixer rewrite)
#
# Written for the make.fun bounty "The First $1,000 Playbook"
# (u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519).
#
# Writes the blind-duel champion plan (C2) byte-for-byte to
# $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
# Deterministic: no randomness, no network, no clock. The plan is
# embedded as one literal so the output is exactly the judged text.
#
# Run: python3 main.py

import os

ENTRY = (
    "Sell AI-built one-page websites to local restaurants, $500 each. "
    "Two clients = $1,000 gross; Stripe takes ~2.9% + $0.30 per payment, "
    "about $29, net ~$971. Day 1: the agent lists 60 restaurants nearby "
    "with no website or a broken one and builds one demo site for a pizza "
    "place. Day 2-4: email 200 owners a link to their own demo; at real "
    "2025 cold-email rates that is ~10 replies and 2 calls, and walk into "
    "15 places with the demo on your phone for 3 more conversations. "
    "Day 5: close two at $500, 50% deposit by Stripe link before you "
    "build. Day 6-7: the agent builds both sites and you collect the "
    "balance. Cost to start: $0, free tiers only. Tonight: list 30 "
    "restaurants whose Google listing has no website, and pick the pizza "
    "place for the demo."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # The grader reads /output as another user: the file must be
    # world-readable (mode 0644) by the time the program exits.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
