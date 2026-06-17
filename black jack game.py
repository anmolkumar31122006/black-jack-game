import random

def deal_cards():
   cards=[11,2,3,4,5,6,7,8,9,10,10,10,10]
   card = random.choice(cards)
   return card

deal_cards()

def calculate_score(cards):
    if sum(cards)==21 and len(cards)==2:
        return 0
    if 11 in cards and sum(cards) > 21:
        cards.remove(11)
        cards.append(1)
    
    return sum(cards)
def compare(u_score,com_score):
    if u_score==com_score:
        print("its a draw")
    elif com_score==0:
        print("you loose , opponent has a blackjack")
    elif u_score==0:
        print("you win ")
    elif u_score > 21:
        print("you went over , you loose")
    elif com_score > 21:
        print("opponent went over , you win")
    elif u_score > com_score:
        print("you win")
    else:
        print("you loose")
def restart_game():
        user_cards=[]
        computer_cards=[]
        is_game_over= False
        for _ in range(2):
         user_cards.append(deal_cards())
         computer_cards.append(deal_cards())
        while not is_game_over:   
                user_score=calculate_score(user_cards)
                computer_score=calculate_score(computer_cards)

                print(f"your cards {user_cards} , your score {user_score}")
                print(f"computer first card {computer_cards[0]}")
                if user_score == 0 or computer_score ==0 or user_score > 21:
                    is_game_over= True
                else:
                    user_should_deal=input("do you want to add another card type 'y'for yes and 'n' for no:  ")
                    if user_should_deal== "y":
                        user_cards.append(deal_cards())
                    else:
                        is_game_over= True
        
        while computer_score!= 0 and computer_score > 17:
            computer_cards.append(deal_cards)
            computer_score=calculate_score(computer_cards)
            
        
        print(f"your hands{user_cards} , your final score {user_score}")
        print(f"computer hands {computer_cards} , computer final score {computer_score}")
        print(compare(user_score,computer_score))    
        
        
while input("doo you want to play  the black jack  game type 'y' for yes and 'n' for no")=="y":
  print(" "*20)
  restart_game()
  

    
    