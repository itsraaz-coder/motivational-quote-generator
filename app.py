import random

quotes = [
    "Small progress every day adds up to big results.",
    "Consistency beats intensity.",
    "Build projects, not just notes.",
    "Learning by doing is the fastest way to grow.",
    "Your future self will thank you for starting today."
]

print("\nWelcome to the Motivational Quote Generator!\n")

while True:
    print(random.choice(quotes))

    choice = input("\nGenerate another quote? (y/n): ")

    if choice.lower() != "y":
        print("\nKeep building amazing things!")
        break