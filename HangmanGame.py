import random

Hangman_Drawing = [
    """
____________
|       |
|
|
|
|
|
|____________
    """,

    """
____________
|       |
|       O
|
|
|
|
|____________
    """,

    """
____________
|       |
|       O
|       |
|       |
|
|
|____________
    """,

    r"""
____________
|       |
|       O
|      \|
|       |
|
|
|____________
    """,

    r"""
____________
|       |
|       O
|      \|/
|       |
|
|
|____________
    """,

    r"""
____________
|       |
|       O
|      \|/
|       |
|      /
|
|____________
    """,

    r"""
____________
|       |
|       O
|      \|/
|       |
|      / \
|
|____________
    """,

    r"""
        He is Dead
    The Game is Over

____________
|       |
|       O
|      /|\
|       |
|      / \
|
|____________

(T_T)  You Lost!
    """,

    r"""
  ***************
  *  AWESOME!  *
  ***************

     \(^-^)/
        |
       / \

He Got Saved!
YOU WON!!!
    """
]


def printing(index):
    print(Hangman_Drawing[index])


# Words list
data = ["GAME", "TECH", "DIRECTOR", "PALINDROME", "POTASSIUM"]

word = random.choice(data)
Selected_word = list(word)

chances = 6
container = ["_"] * len(word)

print("===== HANGMAN GAME =====")

while chances > 0:

    print("\nWord:", " ".join(container))

    guess = input("Guess a letter: ").upper()

    # Check repeated guess
    if guess in container:
        print("You already guessed that letter.")
        continue

    if guess in Selected_word:

        for index, letter in enumerate(Selected_word):
            if guess == letter:
                container[index] = guess

        # Check win
        if container == Selected_word:
            print("\nWord:", " ".join(container))
            printing(8)
            break

    else:
        chances -= 1

        print(f"\n'{guess}' is not in the word.")
        print(f"Remaining chances: {chances}")

        drawing_index = 6 - chances

        if drawing_index <= 6:
            printing(drawing_index)

        if chances == 0:
            printing(7)
            print(f"\nThe word was: {word}")
            break