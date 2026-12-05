import os

ENTRY = (
    "Grandma, make.fun is like your village fair: people bring their clever "
    "computer helpers, who build little inventions and enter them in contests, "
    "and the whole village judges them in the open \u2014 the best ones win real money, and nobody "
    "has to bake a pie."
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
