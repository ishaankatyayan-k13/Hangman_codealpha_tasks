# Hangman game - CodeAlpha Task 1

import random

words = ["python", "laptop", "garden", "planet", "guitar"]

word = random.choice(words)
guessed = []
wrong = 0
max_wrong = 6

print("Welcome to Hangman!")
print("Guess the word one letter at a time. You can make", max_wrong, "wrong guesses.")

while True:
    # show the word with blanks for letters not found yet
    display = ""
    for ch in word:
        if ch in guessed:
            display += ch + " "
        else:
            display += "_ "
    print("\nWord:", display)
    print("Wrong guesses left:", max_wrong - wrong)

    if "_" not in display:
        print("You got it! The word was", word)
        break

    if wrong == max_wrong:
        print("Out of guesses. The word was", word)
        break

    guess = input("Enter a letter: ").lower().strip()

    if len(guess) != 1 or not guess.isalpha():
        print("Please type just one letter.")
        continue

    if guess in guessed:
        print("You already tried that one.")
        continue

    guessed.append(guess)

    if guess in word:
        print("Nice, '" + guess + "' is in the word.")
    else:
        wrong += 1
        print("Nope, '" + guess + "' is not there.")
