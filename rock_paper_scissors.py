import random
import time

options = ("rock", "paper", "scissors")

def main():
    player_wins = 0
    computer_wins = 0
    running = True

    while running:
        computer_choice = random.choice(options)
        chosen_move = player_choice()
        time.sleep(0.4)
        print(f"the computer chose: {computer_choice}")

        if chosen_move == "q":
            score_printer(player_wins, computer_wins)
            running = False
        elif chosen_move == computer_choice:
            print("it's a tie!")
        elif chosen_move == "rock" and computer_choice == "scissors":
            print("you win!")
            player_wins += 1
        elif chosen_move == "paper" and computer_choice == "rock":
            print("you win!")
            player_wins += 1
        elif chosen_move == "scissors" and computer_choice == "paper":
            print("you win!")
            player_wins += 1
        else: 
            print("you lost.")
            computer_wins += 1


def score_printer(p,c):
    print(f"the score is {p} - {c}")



def player_choice():
    while True:
        choice = input("please choose a move (rock, paper, scissors): ").lower()
        if choice in options or choice == "q":
            return choice
        print("pls input a valid choice")
    

if __name__ == "__main__":
    main()

