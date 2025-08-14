import time
import sys
import random

def typewriter(text, min_speed=0.03, max_speed=0.15):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(random.uniform(min_speed, max_speed))
    print()

# Try it out
messages = [
    "Initializing system...",
    "Loading secrets...",
    "Calculating the meaning of life...",
    "Done. It's 42."
]

for msg in messages:
    typewriter(msg)
    time.sleep(1)
