# Hello: asks for your name and a number, then answers. Shows print(), input() and f-strings,
# and which Python runs this file (Cove Python, inside the app on this device).
import platform
import sys

print(f"Hello from Python {platform.python_version()} on {platform.system()}!")

name = input("What's your name? ").strip() or "friend"
print(f"Nice to meet you, {name}.")

while True:
    answer = input("Pick a whole number from 1 to 12: ").strip()
    try:
        number = int(answer)
    except ValueError:
        print(f"{answer!r} is not a whole number. Try again.")
        continue
    if 1 <= number <= 12:
        break
    print("That one is outside 1 to 12. Try again.")

print(f"\nThe {number} times table, {name}:")
for row in range(1, 11):
    print(f"{row:>2} x {number:>2} = {row * number:>3}")

# sys.argv holds the words after the file name: python3 hello.py one two
if len(sys.argv) > 1:
    print("\nYou also gave me:", ", ".join(sys.argv[1:]))
