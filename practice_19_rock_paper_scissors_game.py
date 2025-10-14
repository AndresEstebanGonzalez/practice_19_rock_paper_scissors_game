import time
from random import randint

#Define options
options = {
    1: "Rock",
    2: "Paper",
    3: "Scissors"
}
winner_logic = {
    (1, 3): "Since Rock beats Scissors... You win!",   # Rock beats Scissors
    (2, 1): "Since Paper beats Rock... You win!",   # Paper beats Rock
    (3, 2): "Since Scissors beats Paper... You win!",   # Scissors beats Paper
    (3, 1): "Since Rock beats Scissors... Computer wins!",  # etc.
    (1, 2): "Since Paper beats Rock... Computer wins!",
    (2, 3): "Since Scissors beats Paper... Computer wins!"

}

#Play again question function
def play_again_question():
    play_again = input("Would you like to play again? (y/n)").lower()
    if play_again == "y":
        return True
    elif play_again == "n":
        print("Thanks for playing!")
        exit()
    else:
        print("Please choose a valid option")
        return play_again_question()
while True:
    print("Welcome to Rock, Paper, Scissors!")
    #Request player input
    player_choice = input(
        "Enter your choice \n 1 - Rock \n 2 - Paper \n 3 - Scissors"
        "Please input the corrisponding number."
        )
    #Validate player choice (if a digit and withing the choices)
    if not player_choice.isdigit() or not 1 <= int(player_choice) <=3:
        print("Invalid input! Please choose 1 (Rock), 2 (Paper), or 3 (Scissors).")
        continue
    player_choice_num = int(player_choice)
    player_choice_label = options[player_choice_num]
    print("You chose: ", options[int(player_choice_label)])
    #Computer turn
    time.sleep(1)
    print("Now it's Computer's Turn...")
    time.sleep(1.5)
    print("...")
    time.sleep(1.5)
    random_choice = randint(1,3)
    computer_label = options[random_choice]
    print("Computer choice is: ", computer_label)
    #Winner logic
    if player_choice_label == computer_label:
        print("It's a tie!")
    else:
        print(winner_logic[(player_choice_num, random_choice)])
    play_again_question()
