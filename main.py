import random

rock = 1
paper = 2
scissors = 3
lizard = 4
spock = 5

play_again = "yes"
while play_again == "yes": #Loops the code so that the user can choose to play again after each round
  user_choice = int(input("Let's play Sheldon Cooper's favorite game, Rock-Paper-Scissors-Lizard-Spock! Type a number to play:\n1) Rock\n2) Paper\n3) Scissors\n4) Lizard\n5) Spock\n"))
  computer_choice = random.randint(1, 5)

  if user_choice == computer_choice: #Outcome if the user and computer choose the same number
    print("We both picked the same thing. It's a tie!")
  elif user_choice == 1: #The possible outcomes if the user selects rock
    if computer_choice == 2:
      print("You chose rock; I choose paper. Paper covers rock, so I win!")
    elif computer_choice == 3:
      print("You chose rock; I choose scissors. Rock breaks scissors, so you win!")
    elif computer_choice == 4:
      print("You chose rock; I choose lizard. Rock crushes lizard, so you win!")
    elif computer_choice == 5:
      print("You chose rock; I choose Spock. Spock vaporizes rock, so I win!")

  elif user_choice == 2: #The possible outcomes if the user selects paper
    if computer_choice == 1:
      print("You chose paper; I choose rock. Paper covers rock, so you win!")
    elif computer_choice == 3:
      print("You chose paper; I choose scissors. Scissors cuts paper, so I win!")
    elif computer_choice == 4:
      print("You chose paper; I choose lizard. Lizard eats paper, so I win!")
    elif computer_choice == 5:
      print("You chose paper; I choose Spock. Paper disproves Spock, so you win!")


  elif user_choice == 3: #The possible outcomes if the user chooses scissors
    if computer_choice == 1:
      print("You chose scissors; I choose rock. Rock breaks scissors, so I win!")
    elif computer_choice == 2:
      print("You chose scissors; I choose paper. Scissors cuts paper, so you win!")
    elif computer_choice == 4:
      print("You chose scissors; I choose lizard. Scissors snip lizard's tail, so I win!")
    elif computer_choice == 5:
      print("You chose scissors; I choose spock. Spock uses scissors, so I win!")

  elif user_choice == 4: #The possible outcomes if the user chooses lizard
    if computer_choice == 1:
      print("You chose lizard; I choose rock. Rock crushes lizard, so I win!")
    elif computer_choice == 2:
      print("You chose lizard; I choose paper. Lizard eats paper, so you win!")
    elif computer_choice == 3:
      print("You chose lizard; I choose scissors. Scissors snips lizard's tail, so I win!")
    elif computer_choice == 5:
      print("You chose lizard; I choose Spock. Lizard poisons Spock, so you win!")

  elif user_choice == 5: #The possible outcomes if the user chooses Spock
    if computer_choice == 1:
      print("You chose Spock; I choose rock. Spock vaporizes rock, so you win!")
    elif computer_choice == 2:
      print("You chose Spock; I choose paper. Paper disproves Spock, so I win!")
    elif computer_choice == 3:
      print("You chose Spock; I choose scissors. Spock uses scissors, so you win!")
    elif computer_choice == 4:
      print("You chose Spock; I choose lizard. Lizard poisons Spock, so I win!")

  else: #Executes if the user does not pick one of the options listed
    print(str(user_choice) + " is not a valid number. Please type a number from 1 to 5.")
  
  play_again = input("Play again? (yes/no) ").strip().lower()

  while play_again != "yes" and play_again != "no": #Asks again in case the user says something other than "yes" or "no"
    play_again = input("Sorry, I didn't understand your response. Please input yes or no: ").strip().lower()
    
print("Thanks for playing!")
