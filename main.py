import random

def get_choices():
    player_choice = input("Enter a choice (rock, paper, scissors): ")
    options = ["rock", "paper", "scissors"]
    computer_choice = random.choice(options)
    choices = {"player" : player_choice, "computer" : computer_choice}
    
    return choices


def check_win(player, computer):
    
    print(f"\nYour choice     : {player}")
    print(f"Computer choice : {computer}")
    print("-" * 40)
    
    if player == computer:
        return "🤝 It's a tie!"
    
    elif player == "rock":
        if computer == "scissors":
            return "🏆 Rock smashes scissors! You win!"  
        else:
            return "😔 Paper covers rock! You lose."
    

    elif player == "paper":
        if computer == "rock":
            return "🏆 Paper covers rock! You win!"  
        else:
            return "😔 Scissors cuts paper! You lose."
    
    
    elif player == "scissors":
            if computer == "paper":
                return "🏆 Scissors cuts paper! You win!"  
            else:
                return "😔 Rock smashes scissors! You lose."


    
print("=" * 40)
print("     ROCK | PAPER | SCISSORS")
print("       Player vs Computer")
print("=" * 40)


choices = get_choices()  
result = check_win(choices["player"], choices["computer"]) 
print(result)
print("=" * 40)  
    
    
    
    
    
    
    

# check_win("rock", "paper")
    
# choices = get_choices()
# print(choices)
# def greeting():
#     return "Hi"

# response  = greeting()
# print(response)


# dict = {"name" : "beau", "color": choices}

# food = ["pizza", "carrots", "eggs"]
# dinner = random.choice(food)

# a = 3
# b = 5

# if a > b:
#     print("yes")


# age = 25
# print(f"Jim is {age} years old.")
# print("Jim is "+ str(age) + " years old.")


# age = 20

# if age >= 18:
#     print("You are an adult.")
# else:
#     print("You are a child.")


# age = 20

# if age >= 18:
#     print("You are an adult.")
# elif age > 12:
#     print("You are a teenager.")
# elif age > 1:
#     print("You are a child.")
# else:
#     print("You are a baby")


# choices = {"player" : "rock", "computer" : "paper"}
# p_choice = choices["player"]