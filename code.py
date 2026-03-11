# CODE 1

import random

def deal_card():
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    card=random.choice(cards)
    return card

def calculate_score(cards):
    if sum(cards)==21 and len(cards)==2:
        return 0
    if 11 in cards and sum(cards)>21:
        cards.remove(11)
        cards.append(1)
    return sum(cards)

def compare(user_score,computer_score):
    if user_score>21 and computer_score>21:
        return "you lost!"
    if user_score==computer_score:
        return "Draw!" 
    elif computer_score==0:
        return ("You lost!")
    elif user_score==0:
        return ("You won!")
    elif user_score>21 :
        return ("You lost!")
    elif computer_score>21:
        return("You won!")
    elif user_score>computer_score:
        return ("You won!")
    else:
        return ("You lost!")

def play_game():
    user_cards=[]
    computer_cards=[]
    game_over=False

    for _ in range(0,2):
        user_cards.append(deal_card())
        computer_cards.append(deal_card())

    while not game_over:
        #for the user to continue taking cards
        
        user_score=calculate_score(user_cards)
        computer_score=calculate_score(computer_cards)

        print(f"Your cards:{user_cards},current score= {user_score}")
        print(f"Computer first card:{computer_cards[0]}")
            
        if user_score==0 or computer_score==0 or user_score>21:
            game_over=True
        else:
            another_card=input("Type 'y' for another card and 'n' to continue!").lower()
            if another_card=='y':
                user_cards.append(deal_card())
            else:
                game_over=True

    while computer_score<17 and computer_score!=0:
        #for computer so that the dealer can follow strategy
        computer_cards.append(deal_card())
        computer_score=calculate_score(computer_cards)

    print(f"Your final hand: {user_cards},Your final score{user_score}")
    print(f"Computer's final hand: {computer_cards},Computer Final score={computer_score}")

    print(compare(user_score,computer_score))

start=input("Type 'yes' to start the game and 'no' to pass!").lower()
while start=='yes':
    print("\033[H\033[J", end="")
    play_game()



