import random
def input_str():
    name = input("enter your name: -> ").strip().lower()
    return name

def create_players(players:list):
    count = 0
    while True:
        name = input_str()
        if count%2==0:
            name_1 = name
            player_1 = {"name":name,"amount":1500,"index":0}
            count+=1
        elif count %2!=0:
            name_2 = name
            player_2 = {"name":name,"amount":1500,"index":0}
            break
    players.append(player_1)
    players.append(player_2)
    return players

def current_players(players:list):
    current = players.pop(0)
    players.append(current)
    return current


def dice():
    dice_1 = random.randint(1,6)
    dice_2 = random.randint(1,6)
    print(f"the result is {dice_1} + {dice_2} = {dice_1+dice_2}")
    return dice_1+dice_2

def single_queue(board,players):
    while True:
        current = current_players(players)
        print(f"{current["name"]} You have {current["amount"]}")
        inp = input("enter to roll dice: ")
        roll_dice = dice()
        if current["index"]+roll_dice>23:
            current["amount"]+=200
            print(f"\nYou passed the Start space and received another 200 shekels, You have {current["amount"]}")
            current["index"]=current["index"] + roll_dice-24
        else:
            current["index"] = current["index"]+ roll_dice
        if board[current["index"]]["type"]=="property":
            if board[current["index"]]["owner"]==None:
                if current["amount"]>=board[current["index"]]["price"]:
                    y_n = input(f"Do you want to buy the {board[current["index"]]["name"]} ?, it costs {board[current["index"]]["price"]} [Y/N]: -> ").strip().lower()
                    if y_n=="y":
                        current["amount"] -= board[current["index"]]["price"]
                        board[current["index"]]["owner"]=current["name"]
                        print(f"{board[current["index"]]["name"]} Purchased successfully")
                        print(f"You have some left {current["amount"]}\n")
                    else:
                        print()
            else:
                if board[current["index"]]["owner"]==current["name"]:
                    print("You landed in your spot.")
                elif board[current["index"]]["owner"]!=current["name"]:
                    print("You stumbled into someone else's city.")
                    for player in players:
                        if player["name"]==board[current["index"]]["owner"]:
                            
                            if current["amount"]>=board[current["index"]]["price"]:
                                current["amount"]-=board[current["index"]]["price"]
                                print(f"{current["amount"]} left")
                            else:
                                print("you loose")
                                return 
                for player in players:
                    if player["name"]==board[current["index"]]["owner"]:
                        player["amount"]+=board[current["index"]]["price"]
        elif board[current["index"]]["type"]=="start":
            current["amount"]+=200
        elif board[current["index"]]["type"] == "tax":
            print("You fell at a tax stop.")
            current["amount"]-=board[current["index"]]["amount"]
