
import random

words = ["python", "computer", "program", "coding", "developer"]

word = random.choice(words)

display = ["_"] * len(word)
attempts = 6
guessed_letters = []

print("🎮 Welcome to Hangman Game!")
print(" Guess the correct word!")
print("You have 6 chances.")

while attempts > 0 and "_" in display:

    print("\nWord:", " ".join(display))
    print("Attempts left:", attempts)

    guess = input("Guess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("❌ Please enter only one letter!")
        continue

    if guess in guessed_letters:
        print("⚠️ You already guessed this letter!")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("✅ Correct Guess!")

        for i in range(len(word)):
            if word[i] == guess:
                display[i] = guess

    else:
        attempts -= 1
        print("Wrong Guess!")

if "_" not in display:
    print("\n🎉 Congratulations! You Win!")
    print("The word was:", word)

else:
    print("\n😢 Game Over! You Lose!")
    print("The correct word was:", word)

print("\nThanks for Playing!")
