import random

print("Welcome to Rock, Paper, Scissors Game!")
print("Instructions:")
print("Choose one of the following: rock, paper, or scissors.\n")

# Initialize scores
user_score = 0
computer_score = 0

while True:
    # User input
    user_choice = input("Enter your choice (rock, paper, scissors): ").lower()

    # Validate input
    if user_choice not in ["rock", "paper", "scissors"]:
        print("Invalid choice! Please choose rock, paper, or scissors.\n")
        continue

    # Computer makes a random choice
    computer_choice = random.choice(["rock", "paper", "scissors"])

    print(f"\nYou chose: {user_choice}")
    print(f"Computer chose: {computer_choice}")

    # Game logic
    if user_choice == computer_choice:
        print("It's a tie!")
    elif (user_choice == "rock" and computer_choice == "scissors") or \
         (user_choice == "paper" and computer_choice == "rock") or \
         (user_choice == "scissors" and computer_choice == "paper"):
        print("You win this round!")
        user_score += 1
    else:
        print("Computer wins this round!")
        computer_score += 1

    # Display scores
    print(f"\nScoreboard:")
    print(f"You: {user_score} | Computer: {computer_score}\n")

    # Ask to play again
    play_again = input("Do you want to play another round? (yes/no): ").lower()
    if play_again != "yes":
        print("\nFinal Scores:")
        print(f"You: {user_score} | Computer: {computer_score}")
        print("Thanks for playing!")
        break

    print("-" * 40)
