import random

WORDS = ["python", "computer", "apple", "school", "program"]
MAX_WRONG_GUESSES = 6

HANGMAN = [
    """
       +---+
       |   |
           |
           |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
           |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
       |   |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|   |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|\\  |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|\\  |
      /    |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|\\  |
      / \\  |
           |
    =========
    """
]


def display_word(word, guessed):
    return " ".join(
        letter if letter in guessed else "_"
        for letter in word
    )


def play_hangman():

    word = random.choice(WORDS)
    guessed = []
    wrong = 0

    print("WELCOME TO HANGMAN GAME!")
    print("Guess the hidden word!")
    print("You have 6 wrong attempts.\n")

    while wrong < MAX_WRONG_GUESSES:

        print(HANGMAN[wrong])
        print("Word:", display_word(word, guessed))
        print("Wrong guesses:", wrong)
        print("Remaining chances:", MAX_WRONG_GUESSES - wrong)

        guess = input("Enter one letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Enter only one alphabet letter!\n")
            continue

        if guess in guessed:
            print("Already guessed! Try another letter.\n")
            continue

        guessed.append(guess)

        if guess in word:
            print("Correct guess!\n")

            if all(letter in guessed for letter in word):
                print("Congratulations! YOU WIN!")
                print("The word was:", word)
                break

        else:
            wrong += 1
            print("Wrong guess!\n")

    if wrong == MAX_WRONG_GUESSES:
        print(HANGMAN[wrong])
        print("GAME OVER!")
        print("The correct word was:", word)

    print("\nThanks for playing!")


if __name__ == "__main__":
    play_hangman()