import random

# ---------------------------
# Hangman Game (Advanced)
# ---------------------------

# Word list (expanded)
words = [
    "apple", "tiger", "chair", "plant", "bread",
    "python", "laptop", "school", "garden", "orange",
    "monkey", "bottle", "pencil", "window", "flower"
]

# Hangman stages (6 attempts → 0)
hangman_stages = [
    """
     -----
     |   |
     |   O
     |  /|\\
     |  / \\
     |
    =====
    """,
    """
     -----
     |   |
     |   O
     |  /|\\
     |  /
     |
    =====
    """,
    """
     -----
     |   |
     |   O
     |  /|\\
     |
     |
    =====
    """,
    """
     -----
     |   |
     |   O
     |  /|
     |
     |
    =====
    """,
    """
     -----
     |   |
     |   O
     |   |
     |
     |
    =====
    """,
    """
     -----
     |   |
     |   O
     |
     |
     |
    =====
    """,
    """
     -----
     |   |
     |
     |
     |
     |
    =====
    """
]

# Score
score = 0

print("🎮 Welcome to Hangman Game!")

# Replay loop
while True:

    word = random.choice(words)
    guessed = ["_"] * len(word)
    attempts = 6
    used_letters = []

    print("\n" + "=" * 40)
    print("🔥 New Game Started!")
    print("=" * 40)

    # Game loop
    while attempts > 0:

        print(hangman_stages[6 - attempts])  # Show stage

        print("\nWord: ", " ".join(guessed))
        print("Attempts left:", attempts)
        print("Used letters:", ", ".join(used_letters) if used_letters else "None")

        letter = input("👉 Enter a letter: ").lower()

        # Validation
        if len(letter) != 1 or not letter.isalpha():
            print("⚠️ Enter a valid single letter!")
            continue

        if letter in used_letters:
            print("⚠️ Already used!")
            continue

        used_letters.append(letter)

        # Check guess
        if letter in word:
            print("✅ Correct!")
            for i in range(len(word)):
                if word[i] == letter:
                    guessed[i] = letter
        else:
            print("❌ Wrong!")
            attempts -= 1

        # Win check
        if "_" not in guessed:
            print("\n🎉 YOU WON!")
            print("The word was:", word)
            score += 1
            break

    # Lose check
    if "_" in guessed:
        print(hangman_stages[0])  # Full hangman
        print("\n💀 YOU LOST!")
        print("The word was:", word)

    print("\n📊 Score:", score)

    # Replay
    play_again = input("\nPlay again? (yes/no): ").lower()
    if play_again != "yes":
        print("\n👋 Thanks for playing!")
        break