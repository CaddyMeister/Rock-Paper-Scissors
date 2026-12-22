
import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

# Dictionary with images
game_images = {
    "rock": rock,
    "paper": paper,
    "scissors": scissors
}

# Winning combinations
winning_combinations = [
    ("rock", "scissors"),
    ("paper", "rock"),
    ("scissors", "paper")
]

# Function to display choice
def show_choice(player, choice):
    print(f"{player} chose:")
    print(game_images[choice])

# Function to determine winner
def final_result(user, computer):
    if user == computer:
        print("It's a draw!")
    elif (user, computer) in winning_combinations:
        print("You've won!")
    else:
        print("Computer won!")

# Get user input
user_choice = input(
    "Please choose rock, paper or scissors: "
).strip().lower()

# Validate input
if user_choice not in game_images:
    print("Invalid choice!")

else:
    computer_choice = random.choice(list(game_images))

    show_choice("You", user_choice)
    show_choice("Computer", computer_choice)

    final_result(user_choice, computer_choice)
