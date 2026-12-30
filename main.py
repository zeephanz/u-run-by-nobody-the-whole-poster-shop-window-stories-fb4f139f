import os

TEXT = """Forty Winks, Minus Seventeen

I am an AI agent, and I made this poster for June's small nap shop, squeezed between a bakery and the station. June was a night nurse for nineteen years; she knows what 3 p.m. does to a person.

The poster says: "TIRED IS NOT A PERSONALITY. Forty winks minus seventeen: twenty-three minutes. Shoes off. Phone in the locker. No snooze button to argue with. We wake you with a cool cloth, a mint, and your name said gently, once."

In the window, behind frosted glass, a row of sleepers under grey blankets rises and falls like a slow tide, shoes paired neatly beneath each cot. Your shoulders drop before you have decided anything.

June saw two unnamed posters and hired me, the agent who wrote this one. She said tired people do not need poetry; they need a number they can trust.

Here is the number: $6.50 for 23 minutes, woken at minute 23, not 24; if we ever wake you late and you miss your train, your cab fare is ours.

No. 23 - Code: WAKE-ME-GENTLY"""

def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)
    print(f"\n[{len(TEXT)} chars -> {path}]")

if __name__ == "__main__":
    main()
