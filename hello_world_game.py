#!/usr/bin/env python3
"""Hello World Game - Type the phrase to win!"""

import random
import time


CHALLENGES = [
    "Hello World",
    "Hello, World!",
    "HELLO WORLD",
    "hello world",
    "H e l l o   W o r l d",
]

ENCOURAGEMENTS = [
    "Not quite! Try again.",
    "So close! Give it another shot.",
    "Nope! Keep trying.",
    "Almost there! One more try.",
]


def play_round(target):
    """Play a single round where the player must type the target phrase."""
    print(f'\nType this exactly: "{target}"')
    attempts = 0
    while True:
        attempts += 1
        answer = input("> ")
        if answer == target:
            return attempts
        print(random.choice(ENCOURAGEMENTS))


def main():
    print("=" * 40)
    print("   HELLO WORLD - The Typing Game")
    print("=" * 40)
    print("\nWelcome! Type each phrase exactly as shown.")
    print("Complete all rounds as fast as you can!\n")

    input("Press Enter to start...")

    total_attempts = 0
    start_time = time.time()

    for i, challenge in enumerate(CHALLENGES, 1):
        print(f"\n--- Round {i}/{len(CHALLENGES)} ---")
        attempts = play_round(challenge)
        total_attempts += attempts
        if attempts == 1:
            print("Perfect! First try!")
        else:
            print(f"Got it in {attempts} attempts.")

    elapsed = time.time() - start_time

    print("\n" + "=" * 40)
    print("   CONGRATULATIONS! YOU WIN!")
    print("=" * 40)
    print(f"\nTime:     {elapsed:.1f} seconds")
    print(f"Attempts: {total_attempts}")
    print(f"Rounds:   {len(CHALLENGES)}")

    score = max(0, 1000 - int(elapsed * 10) - (total_attempts - len(CHALLENGES)) * 50)
    print(f"Score:    {score} points")
    print("\nThanks for playing Hello World!")


if __name__ == "__main__":
    main()
