import random
item_list=["Rock","Paper","Scissors"]

user_choice = input("Enter your move = Rock, Paper , Scissor: ")
user_choice = user_choice.capitalize()

comp_choice = random.choice(item_list)

print(f"User choice = {user_choice}, Computer choice = {comp_choice}")

if user_choice == comp_choice:
        print("B")
    else:
        print("Rock smashes Scissor = You win") 


elif user_choice == "Paper":
    if comp_choice == "Scissors":
        print("Scissors cut Paper = Computer Win")
    else:
        print("Paper covers Rock = You win")

elif user_choice =="Scissors":
    if comp_choice == "Rock":
        print("Rock smashes Scissors = Computer Wins") 
    else:
        print("Scissors cut paper = You win")
else:   
    print("Invalid input! Please choose Rock, Paper, or Scissors.")