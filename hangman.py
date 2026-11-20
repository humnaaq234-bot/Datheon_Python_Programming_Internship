import random

# List of English words
WORDS = [
    "technology", "computer", "programming",
    "internship", "keyboard", "developer",
    "software", "database", "network",
    "algorithm", "security", "laptop"
]

# Hangman stages (0 to 6 mistakes)
HANGMAN = [
    """
     +---+
     |   |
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
    =========
    """,
    """
     +---+
     |   |
     O   |
     |   |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|   |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    /    |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    / \\  |
    =========
    """
]


def display_word(word, guessed_letters):
    """Display guessed letters and hide the remaining letters."""
    return " ".join(
        letter if letter in guessed_letters else "_"
        for letter in word
    )


def play_game():

    secret_word = random.choice(WORDS)
    guessed_letters = set()
    wrong_guesses = 0
    max_attempts = 6

    print("\n================================")
    print("       HANGMAN WORD GAME")
    print("================================")
    print("Guess the hidden word!")
    print("You have 6 incorrect attempts.")

    while wrong_guesses < max_attempts:

        print(HANGMAN[wrong_guesses])

        print("Word:", display_word(secret_word, guessed_letters))

        print("Guessed letters:",
              ", ".join(sorted(guessed_letters)) or "None")

        print("Remaining attempts:",
              max_attempts - wrong_guesses)

        guess = input("\nEnter a letter: ").strip().lower()

    
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter only one alphabet letter!")
            continue

        
        if guess in guessed_letters:
            print("You already guessed this letter. Try another!")
            continue

        guessed_letters.add(guess)

        # Check correct or incorrect guess
        if guess in secret_word:
            print("Correct guess!")

        else:
            wrong_guesses += 1
            print("Wrong guess! Try again.")

        # Check winning condition
        if all(letter in guessed_letters for letter in secret_word):
            print("\n" + HANGMAN[wrong_guesses])
            print("Word:", secret_word)
            print("\nCONGRATULATIONS! YOU WON!")
            return

    # Losing condition
    print(HANGMAN[max_attempts])
    print("\nGAME OVER!")
    print("The correct word was:", secret_word)


# Main program
def main():

    while True:
        play_game()

        choice = input(
            "\nWould you like to play again? (yes/no): "
        ).strip().lower()

        if choice not in ("yes", "y"):
            print("\nThank you for playing Hangman!")
            break


if __name__ == "__main__":
    main()