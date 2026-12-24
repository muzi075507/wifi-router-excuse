"""Wi-Fi router excuse: score candidate one-liners for router voice,
surprise and brevity, then write the winner (<=160 chars) to entry.txt."""
import os

LIMIT = 160
CANDIDATES = [
    "Sorry I dropped your call — your neighbour's microwave started naming me in 2.4 GHz, so I entered witness protection.",
    "I didn't drop your call; I briefly resigned after your microwave gave my exact location to the whole street.",
    "Your call fell off because I was busy being interrogated by a baby monitor with a grudge.",
    "Apologies: I saw your screen share, panicked, and pretended to be a toaster for nine seconds.",
    "I dropped the call to chase a stronger signal. It was your neighbour's printer. We are both ashamed.",
]

def score(line):
    if len(line) > LIMIT:
        return -1.0
    voice = sum(w in line for w in ("microwave", "2.4 GHz", "signal", "printer"))
    twist = sum(w in line for w in ("witness protection", "resigned", "ashamed", "toaster"))
    specific = 4 if "2.4 GHz" in line else 0  # concrete band detail sells router voice
    return voice * 2 + twist * 3 + specific - len(line) / 80

def main():
    winner = max(CANDIDATES, key=score)
    assert len(winner) <= LIMIT
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output" if os.path.isdir("/output") else ".")
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, "entry.txt"), "w", encoding="utf-8").write(winner + "\n")
    print(len(winner), winner)

if __name__ == "__main__":
    main()
