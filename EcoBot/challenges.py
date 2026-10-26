
import random

CHALLENGES = [
    "Carry a reusable water bottle today.",
    "Switch off lights when leaving a room.",
    "Avoid using a single-use plastic bag.",
    "Separate recyclable waste correctly.",
    "Plan your meals to reduce food waste.",
    "Check for leaking taps at home.",
    "Reuse a container instead of buying a new one."
]


def get_daily_challenge():
    return random.choice(CHALLENGES)
