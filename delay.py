"""Turn a tempo (BPM) into delay times in milliseconds."""
import sys

NOTES = {"1/4": 1.0, "1/8": 0.5, "1/16": 0.25}


def delay_ms(bpm, note="1/4"):
    if bpm <= 0:
        raise ValueError("BPM must be above 0")
    return round(60000 / bpm * NOTES[note], 2)


def main():
    bpm = float(sys.argv[1]) if len(sys.argv) > 1 else 120.0
    for note in NOTES:
        print(f"{note}: {delay_ms(bpm, note)} ms")


if __name__ == "__main__":
    main()
