import random

word_list = [
    ("pizza", "it's one of the fast food of some slices"),
    ("beach", "Best place to see sun and moon"),
    ("light", "fastest thing in solar system"),
    ("wifi", "it is the most important thing for IT job holders"),
    ("tata", "a company with full of donations")
]

secret_word, hint = random.choice(word_list)
guessed_word = ["_"] * len(secret_word)
guessed_letters = []
max_incorrect_guesses = 5
incorrect_guesses = 0

print(" Welcome to Hangman!!")
print("Hint:", hint)
print("Guess the word: " + " ".join(guessed_word))

while incorrect_guesses < max_incorrect_guesses and "_" in guessed_word:
    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print(" Please enter a single letter.")
        continue

    if guess in guessed_letters:
        print(" You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        for idx, letter in enumerate(secret_word):
            if letter == guess:
                guessed_word[idx] = guess
        print(" Correct!")
    else:
        incorrect_guesses += 1
        print(f" Wrong! You have {max_incorrect_guesses - incorrect_guesses} guesses left.")

    print("Current word: " + " ".join(guessed_word))
    print("Guessed letters: " + ", ".join(guessed_letters))

if "_" not in guessed_word:
    print(" Congratulations! You guessed the word:", secret_word)
else:
    print(" Game over! The word was:", secret_word)
