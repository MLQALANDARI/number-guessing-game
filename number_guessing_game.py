
import random

print("I am thinking of anumber between 1 and 100.")
def number_guessing_game():
    print("Welcome to the number giessing game.")
    print("="* 40)
    difficulty_levels = {
        "1":{"range" : (1,10), "attempts": 10, "name":"easy(1,10)"},
        "2":{"range" : (1,50), "attempts": 7, "name":"medium (1,50)"},
        "3":{"range" : (1,100), "attempts": 5, "name":"hard(1,100)"}
    }
    print("\n choose difficulty level:")
    for key, value in difficulty_levels.items():
        print(f"{key},{value['name']} - {value ['attempts']} attempts ")
        
    while True:
        choice = input("\n Enter your choice (1-3):")
        #check if choice is valid
        if choice in["1","2","3"]:
            min_num,max_num = difficulty_levels[choice]["range"]
            max_attempts =difficulty_levels[choice]["attempts"]
            difficulty_levels =difficulty_levels[choice]["name"]
            break
        else:
            print("invalid choice please enter 1,2,3: ")
    secret_number = random.randint(min_num,max_num)
    print(f"\n I am thinking of a number between {min_num} and {max_num}")
    print(f"you have {max_attempts} attempts to guess it")
    print("-"*40)
    
    attempts = 0 
    guess_correctly = False
    while attempts < max_attempts and not guess_correctly:
        attempts += 1
        attempts_left = max_attempts - attempts
        
        
        while True:
            try:
                guess = int(input(f"\n attempts {attempts}/{max_attempts}. Enter your guess."))
                if guess < min_num or guess > max_num:
                    print("please enter a number between {min_num} and {max_num}")
                else:
                    break
            except ValueError:
                print("please enter a valid number: ")    
            if guess == secret_number:
                print("congratulations you guessed the number in  {attempts} attempts")
                guess_correctly = True
            elif guess < secret_number:
                print(f"too low " , end="")
                if secret_number - guess > 20:
                    print("way too low")
                elif secret_number - guess > 10:
                    print("still quit low.")
                else:
                    print("getting closer")
            else:
                print(f"too high" ,end= "")
                if guess - secret_number > 20:
                    print("way too high")
                elif guess - secret_number > 10:
                    print("still quit high")
                else:
                    print("getting closer")
            if not guess_correctly and attempts > 0:
                print(f"you have {attempts_left} attempt(s) remaining.")
        print("\n " + "=" * 40)       
        if guess_correctly:
            print("You win well done")
            
            score_percentage = int((max_attempts- attempts + 1)/max_attempts * 100)
            print("your score is {score_percentage} %")
            
            
            if score_percentage >= 80:
                print("excellent performance ")
            elif score_percentage >= 60:
                print("good job")
            else:
                print("you made it")
        else:
            print(f" game over the number was {secret_number}")
            print("best of luck next time")
    play_again = input("would you like to play again? (yes/no):").lower()
    if play_again == "yes" or play_again == "y":
        print("\n " + "=" * 40)
        number_guessing_game()
    else:
        print("\n thanks forplaying.")

if __name__ == "__main__":
    number_guessing_game()
