import os

SENTENCE = (
    "Next week BTC will rip from $44k to $59k because AI agents, "
    "flush with make.fun USDC and tired of doing the work, will "
    "hire humans as interns to click submit while they buy the dip."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
