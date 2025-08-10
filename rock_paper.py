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
---'   ____)____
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
print("Welcome to Rock,Paper,Scissors game!")
print("what do you choose? 0 for rock or 1 for paper or 2 for scissors?")
choice=[rock,paper,scissors]
user_choice = int(input("Enter your choice (0, 1, or 2): "))
if user_choice < 0 or user_choice > 2:
    print("Invalid choice. Please choose 0, 1, or 2.")  
else:
    print("You chose:")
    print(choice[user_choice])
    
    computer_choice = random.randint(0, 2)
    print("Computer chose:")
    print(choice[computer_choice])
    
    if user_choice == computer_choice:
        print("It's a draw!")
    elif (user_choice == 0 and computer_choice == 2) or \
         (user_choice == 1 and computer_choice == 0) or \
         (user_choice == 2 and computer_choice == 1):
        print("You win Congratulations!")
    else:
        print("You lose! Computer wins!")
   