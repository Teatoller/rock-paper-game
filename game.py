# create a simple rock, a paper, scissors game
# a player can play against the computer
# a player can choose rock, paper, or scissors
# rock beats scissors, scissors beats paper, paper beats rock
# a player can also choose to quit the game
# the game keeps track of the score
# the game ends when one player chooses to quit
# the game announces the winner


import random


def play_game():
    # add a welcome message
    print("Welcome to Rock, Paper, Scissors!")
    # Initialize scores
    choices = ['rock', 'paper', 'scissors']
    player_score = 0
    computer_score = 0

    while True:
        player_choice = input(
            "Enter rock, paper, scissors or quit to end the game: ").lower()
        if player_choice == 'quit':
            break
        if player_choice not in choices:
            print("Invalid choice. Please try again.")
            continue

        computer_choice = random.choice(choices)
        print(f"Computer chose: {computer_choice}")

        if player_choice == computer_choice:
            print("It's a tie!")
        elif (player_choice == 'rock' and computer_choice == 'scissors') or \
             (player_choice == 'scissors' and computer_choice == 'paper') or \
             (player_choice == 'paper' and computer_choice == 'rock'):
            print("You win!")
            player_score += 1

        else:
            print("Computer wins!")
            computer_score += 1
    # Announce final scores
    print(f"Final Scores - You: {player_score}, Computer: {computer_score}")
    if player_score > computer_score:
        print("Congratulations! You are the overall winner!")
    elif computer_score > player_score:
        print("Computer is the overall winner! Better luck next time.")
    else:
        print("The game ended in a tie!")
    print("Thanks for playing!")


if __name__ == "__main__":
    play_game()
