import random

questions = [{"question": "Solve: 7 + 5 * 3?","answer":22 },
             {"question": "what's the next number: 3, 9, 27, ?","answer": 81},
             {"question": "Whats the next number: 2, 4, 8, 16, ?","answer": 32},
             {"question": "What's 7 + 2/2 * 3?","answer":10 },
             {"question": "What's the cube root of 216?","answer": 6},
             {"question": "What is hypotenuse for sides 3, 4 ?","answer": 5},
             {"question": "What's the next number 1, 8, 27, ?","answer": 64},
             {"question": "Which one is odd 3, 5, 7, 11, 15, 17 ?", "answer": 15}
             ]
# Taking choice
player = {
            "hp" : 100,
            "gold": 0
        }
def player_choice():
    return input("Enter 'left' or 'right': ").strip().lower()

def min_hp():
    return player['hp'] > 0

def death_by_hp():
    if not min_hp():
        print("Hp finished!, You die...💀")
        return False
    
def gain_hp(amount):
    if player["hp"] + amount <= 100:
        player['hp'] += amount
        print(f"You gain {amount} hp")
    
def hit_trap(amount):
    print("You hit a trap🪤🎯")
    player["hp"] -= amount
    print(f"hp decreased by {amount}: hp -{amount} ⬇️")

    if not min_hp():
        print("💀 You have died!")
        return False

def show_status():
    print(f"hp: {player['hp']}⚡\ngold: {player['gold']}🪙") 
    
def quiz():
    print("ENTERED RIDDLE AREA 🧑‍🏫👩‍🔬")
    question = random.choice(questions)

    print("Your question:\n",question["question"])
    try:
        answer =int(input("Give your answer: "))
    except (ValueError,TypeError):
        return False

    if answer == question["answer"]:
        print("Correct! ✅")
        gold(500)
        return True
    print("wrong! ❌")
    hit_trap(50)
    return False

def gold(amount):
    player["gold"] += amount
    print(f"You found {amount} gold!🪙")

def show_score():
    print(f"Survived the game with:\nHP: {player['hp']}\ngold: {player['gold']}") 

def position_1():
    print("ENTERED TREASURE ROOM💎🐉")

    while True:
        choice = input("Choices: 'steal' or 'sneak': ").strip().lower()
        if choice in ['steal','sneak']:
            break

    if choice == 'sneak':
       print("You sneaked past the dragon and got gold!🐉")
       gold(500)
       show_status()
       return True
    else:   #sneak
        print("You hit the trap. HP decreased to 50")
        hit_trap(50)
        show_status()
        return True

def position_2():
    print("ENTERED TRAP ROOM🪤💥")
    while True:
        choice = input("Choices: 'jump' or 'crawl': ").strip().lower()
        if choice in ['jump','crawl']:
            break
    if choice == 'jump':
        print("You cleared!🧨")
        gold(500)
        show_status()
        return True
    else:  #crawl
        hit_trap(50)
        show_status()
        print("Room cleared🎊")
        return True
    

def position_3():
    print("YOU ENTERED DEATH ROOM💀")
    print("Bad luck,You lost!🥲")
    return False

def position_4():
    print("YOU ENTERED FATE ROOM🤞🌠")
    print("Only your luck can save you.You have two options\n1. Roll the die and draw a six\n2. Die")
    option = input("So, do you want to roll the die(yes/no)?: ").strip().lower()
    if option != "yes":
        print("You die without stress..💀")
        return False
    draw = random.randint(1,6)
    if draw == 6:
        print("Luck master! You win against all odds...🔥")
        gold(5000)
        show_status()
        return True
    print("You die!💀")
    return False

def position_5():
    print("YOU ENTERED LUCK😶/DARE ROOM💪")
    print("You either dare or you trust your luck and flip a coin")
    option = input("Do you want to dare(yes/no)? : ").strip().lower()
    if option == "yes":
        if quiz():
            gold(500)
            print("Congrats!, You earned it🔥")
            return True
        else:
            print("Better luck next time.💀")
            return False
    else:
        print("FLIP TAILS TO WIN ")
        print("Flipping a coin....")
        coin = random.randint(1,2)
        if coin == 1:
            print("Congrats!,You win..")
            return True
        
        print("You flipped a HEAD , You die💀")
        return False

def position_6():
    print("YOU ENTERED RIDDLE ROOM 🧑‍🏫")
    print("Solve the problem to escape..")
    if quiz():
        gold(500)
        print("Congrats!,You survived 🔥")
        return True
    else:
        print("You die, Better luck next time..💀")
        return False
    
def position_7():
    print("YOU ENTERED ARROW CHAMBER 🏹🎯")
    print("three(3) arrow will be shooted at you\nyou either 'run' or 'duck'")
    i = 1
    count = 0
    while i<=3:
        i  += 1
        try:
            player_arrow = input("'run' or 'duck'? ").strip().lower()
        except (ValueError,TypeError):
            player_arrow = None
        arrow = random.choice(['down','top'])
        if (arrow == 'down' and player_arrow == 'run') or (arrow == 'top' and player_arrow == 'duck'):
            count += 1
            print(f"You survived {count} arrow(s)")
            gain_hp(10)
        else:
            print("Arrow hit🎯💥")
            hit_trap(20)
            death_by_hp()
    print("You survived the arrows..💥")
    show_status()
    return True

def position_8():
    print("NUMBER GUESSING GAME 💭🤔")
    attempts = 7
    final = 50
    print(f"Guess the number between 1 to {final} in {attempts} attempts")
    num = random.randint(1,final)
    ctr = 0
    while ctr <= attempts:
        try:
            print(f"Remaining attempts: {attempts - ctr}")
            guess = int(input("Guess the number between 1 to 50: "))
            if not (guess >=1 and guess <= final):
                print("guess the number in your range")
            ctr += 1
            if guess > num:
                print("Too High! ⬇️")
            elif guess < num:
                print("Too low! ⬆️")
            else:
                print("You cleared the level 🔥")
                return True    
        except (ValueError,TypeError):
            continue
    print("Attempts finished!, You die!💀")
    return False

def position_9():
    num = str(random.randint(1000,9999))
    attempts = 20
    s = ["X"]*4
    ctr = 0
    while ctr <= attempts:
        ctrr = 0
        ctr += 1
        try:
            guess = str(int(input("Guess the four digit number: ")))
            for i in range(4):
                if num[i] == guess[i]:
                    s[i] = num[i]
                    ctrr += 1

            if guess == num:
                print("Master mind!, you  clear the level 🔥")
                return True
            else:
                print(f"You got {ctrr} places correct\nremaining attempts: {11-ctr}")
                for i in s:
                    print(i,end=" ")
                print()
                
        except (ValueError,TypeError):
            continue
    
    print("You die! 💀, the number was",num)
    return False

def position_10():
     print("DIE ROLLING🎲")
     print("You roll two dies and so does computer. The one with highest total wins..")
     die = input('Roll the die(yes/no)? ').strip().lower()
     if die == 'no':
         return False
     player_sum = 0
     computer_sum = 0
     for _ in range(2):
         player_sum += random.randint(1,6)
         computer_sum += random.randint(1,6)
     if player_sum >  computer_sum:
         print(f"computer total: {computer_sum}. You survived! with total {player_sum}")
         return True
     elif player_sum == computer_sum:
         print("Scores are leveled! You surivive 🕊️")
         return True
     else:
         print(f"Your total:{player_sum}. Computer wins with total {computer_sum}")
         hit_trap(50)
         return False
primary_rooms = [
    {"room": position_1},
    {"room": position_2}
]
secondary_rooms = [
        {"room": position_4},
        {"room": position_3},
        {"room": position_5},
        {"room": position_6},
    ]

final_rooms = [
    {"room": position_7},
    {"room": position_8},
    {"room": position_9},
    {"room": position_10},
]
def adventure():
    print("""
    🏰 Welcome to the Dungeons of Fate! 🏰
    Your goal: survive traps, solve riddles, and collect gold.
    Make your choices wisely... one wrong step could be your last.
    """)
    choice = player_choice()
    if choice == "left":
        if random.choice(primary_rooms)["room"]():
            choice = player_choice()
            if choice == "left":
                if random.choice(secondary_rooms)["room"]():
                    choice = player_choice()
                    if choice == "left":
                        return random.choice(final_rooms)["room"]()
                    elif choice == "right":
                        return random.choice(final_rooms)["room"]()
                    else:
                        print("Invalid choice. Please try again")
            elif choice == "right":
                if random.choice(secondary_rooms)["room"]():
                    choice = player_choice()
                    if choice == "left":
                        return random.choice(final_rooms)["room"]()
                    elif choice == "right":
                        return random.choice(final_rooms)["room"]()
                    else:
                        print("Invalid choice. Please try again")
            else:
                print("Invalid choice. Please try again")
    elif choice == "right":
        if random.choice(primary_rooms)["room"]():
            choice = player_choice()
            if choice == "left":
                return random.choice(secondary_rooms)["room"]()
            elif choice == "right":
                return random.choice(secondary_rooms)["room"]()
            
    else:
        print("Invalid choice. Please try again")
    

   
    

def main():
    #  playing game!
    while True:
        player["hp"], player["gold"] = 100,0
        if adventure():
            show_score()
            
        
        replay = input("Want to play again?(yes/no): ").strip().lower()
        if replay != 'yes':
            break

if __name__ == "__main__":
    main()

