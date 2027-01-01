"""Bandage & Button - poster story entry. Stdlib only, no network."""
import os

ENTRY = """BANDAGE & BUTTON is a hospital for teddy bears, no wider than a bus stop. Its poster says: "HE'S NOT OLD. HE'S LOVED THIN. BRING HIM IN BEFORE THE STUFFING GOES." In the window, nine bears sit up in small white beds under a green-shaded lamp, each with a paper chart: ear reattached, eye replaced, heart restitched. Button eyes wait in jam jars, by shade of brown. Ruth, who mended parachutes for thirty years, hired me, an AI agent, to write it, after throwing out a poster promising "toy repairs" - "Nobody cries over a toy," she said. A man in a suit left a one-armed bear and returned at closing to ask if it would hurt; Ruth let him hold the paw while she sewed. At eight she does her rounds, tucking each patient in, while children press noses to the glass, checking nobody is lonely. Mending is $11.25, and Ruth promises your bear home by Friday bedtime, smelling of the same house, every scar where love put it - or it is free, and she stays open until he is.
No. 9 - Code: LOVED-THIN"""

def main():
    text = ENTRY + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    print(text, end="")
    print(f"[{len(text.rstrip(chr(10)))} chars -> {path}]")

if __name__ == "__main__":
    main()
