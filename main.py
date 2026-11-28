import random

choices = {
    "rock": "🪨",
    "paper": "📄",
    "scissors": "✂️"
}

def play_rock_paper_scissors(score=0):

    while True:

        print("\nRock Paper Scissors")
        print("1. Rock")
        print("2. Paper")
        print("3. Scissors")

        choice = input("Choose an option: ").lower().strip()

        if choice not in choices:
            print("Invalid choice! Try again.")
            continue

        computer_choice = random.choice(list(choices.keys()))

        print(f"\nYou chose: {choices[choice]}")
        print(f"Computer chose: {choices[computer_choice]}")

        if choice == computer_choice:
            print("It's a tie!")

        elif (
            (choice == "rock" and computer_choice == "scissors")
            or (choice == "paper" and computer_choice == "rock")
            or (choice == "scissors" and computer_choice == "paper")
        ):
            score += 2
            print("You win!")

        else:
            score -= 2
            print("You lose!")

        print(f"Your score: {score}")

        retry = input("\nEnter 0 to play again: ")

        if retry != "0":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    play_rock_paper_scissors()