import random

words = ["orange", "peach", "banana", "pear", "grape", "pineapple", "apple", "tomato", "water", "book", "home"]

word = random.choice(words)

guessed_letters = set()

while True:
    display_word = ""
    for c in word:
        if c in guessed_letters:
            display_word += c + " "
        else:
            display_word += "_ "

    print("\nword:", display_word)

    if "_" not in display_word:
        print("You win")
        break

    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("1 letter at a time")
        continue

    if guess in guessed_letters:
        print("you used this letter")
        continue

    guessed_letters.add(guess)

    if guess in word:
        print(f"correct letter '{guess}' is in word")
    else:
        print("incorrect letter")