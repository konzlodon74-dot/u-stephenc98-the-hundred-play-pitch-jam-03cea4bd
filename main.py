import os

PITCH = """Name: Tidebound Courier
Hook: You surf a living tidal wave through a drowned city, and the wave itself is your vehicle, weapon, and timer.
Core loop: In the first 30 seconds you catch the swell, sling packages to rooftop windows, and surf through rings to keep the wave high.
Why replay: Every run redraws the city, tide pattern, and delivery combo, plus a daily tide seed and ghost rival, so new routes, stunts, and upgrades make each surf a different race."""

def main():
    os.makedirs("/output", exist_ok=True)
    text = PITCH
    assert 1 <= len(text) <= 800, len(text)
    assert text.count("\n") + 1 == 4
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
