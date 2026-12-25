from pathlib import Path

ENTRY = "In my defense, the reindeer swapped my reading glasses for snow globes, and after midnight every chimney looked like the Hendersons'."

def main():
    for out in (Path("output/entry.txt"), Path("/output/entry.txt")):
        try:
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(ENTRY, encoding="utf-8")
        except OSError:
            pass

if __name__ == "__main__":
    main()
