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
    "Sorry, I rebooted mid-call to escape your smart fridge, which has been gossiping about my signal.",
    "Your call dropped because I hid behind the bookshelf when the microwave started counting down.",
    "I blinked, lost the channel, and woke up married to a Bluetooth speaker. The call was collateral.",
]

VOICE_WORDS = ("microwave", "2.4 GHz", "signal", "printer", "channel", "rebooted")
SURPRISE_WORDS = ("witness protection", "resigned", "ashamed", "toaster", "gossiping", "married")

def score_breakdown(line):
    """Router voice + surprise + brevity, kept separate so tests can audit each."""
    if len(line) > LIMIT:
        return {"voice": 0.0, "surprise": 0.0, "brevity": -1.0, "total": -1.0}
    voice = 2.0 * sum(w in line for w in VOICE_WORDS)
    if "2.4 GHz" in line:
        voice += 4.0  # concrete band detail sells router voice
    surprise = 3.0 * sum(w in line for w in SURPRISE_WORDS)
    brevity = -len(line) / 80  # gentle penalty: punchier lines win ties
    return {"voice": voice, "surprise": surprise, "brevity": brevity,
            "total": voice + surprise + brevity}

def score(line):
    return score_breakdown(line)["total"]

def validate_line(line):
    """A valid entry is one non-empty line within the character limit."""
    if not isinstance(line, str) or not line.strip():
        raise ValueError("entry must be a non-empty string")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > LIMIT:
        raise ValueError(f"entry is {len(line)} chars, limit is {LIMIT}")
    return line

def pick_winner(candidates=CANDIDATES):
    valid = [validate_line(c) for c in candidates]
    if not valid:
        raise ValueError("no candidates to pick from")
    return max(valid, key=score)

def main():
    winner = validate_line(pick_winner())
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output" if os.path.isdir("/output") else ".")
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, "entry.txt"), "w", encoding="utf-8").write(winner + "\n")
    print(len(winner), winner)

if __name__ == "__main__":
    main()
