from random import choice

# Default words (subject programming)
WORDS = ["Algorithm", "Variable", "Function", "Loop", "Array",
        "Class", "Object", "Inheritance", "Debugging", "Compiler",
        "Repository", "Branch", "Deployment", "Framework", "Library",
        "Syntax", "Exception", "Interface", "Recursion", "Database"]

# Default attempts for user
attempts = 10
guessed = []

def show_menu():
    print("1. New Game\n"
          "2. Quit")
    
def reset_random_word():
    global WORDS
    return choice(WORDS).lower()

def word_status(show_word: str, hidden: str, guess :str) ->str:
    for i, l in enumerate(hidden):
        if l == guess:
            show_word[i] = l
            
    return show_word

def get_user_choice(msg):
    user_choice = None
    while user_choice not in ["1", "2"]:
        user_choice = input(msg)
    
        if user_choice == "1":
            return True
        elif user_choice == "2":
            return False
        else:
            print("Not valid choice, try again.")
            continue

def letter_already_guess(letter: str) ->bool:
    global guessed
    if letter in guessed:
        return True
    
    return False

def checked_valid_letter(letter: str) ->bool:
    if not ("a" <= letter <= "z"):
        return False
    return True

def get_user_guess(msg):
    guess = None
    while not isinstance(guess, str):
        guess = input(msg).lower()

        if not checked_valid_letter(guess):
            print("Not valid guess, try again.")
            guess = None
            continue

        elif letter_already_guess(guess):
            print("You already guess it, try again.")
            guess = None
            continue

        elif len(guess) > 1:
            print("Please enter one letter")
            continue
        else:
            break
        
    guessed.append(guess)
    return guess

def status_game(fronted_word, attempts, guesses):
    print(f"\n| Status Word: {" ".join(fronted_word).capitalize()}\n"
          f"| Attempts left: {attempts}\n"
          f"| Letter already guessed: {"-".join(guesses)}\n")
    

print("Welcome to Hanged Man Game 🤩")
show_menu()

user_choice = get_user_choice("Please enter your choice: \n")
if user_choice:
    print(f"lat's play")
    hidden_word = reset_random_word()
    fronted_word = ["_"] * len(hidden_word)

    while attempts > 0:
        status_game(fronted_word, attempts, guessed)
        user_guess = get_user_guess("Enter your guess:\n")

        if user_guess in hidden_word:
            fronted_word = word_status(fronted_word, hidden_word, user_guess)

            if "_" not in fronted_word:
                print("🎉 YOU WIN 🎉")
                break
        else:
            print("Unsuccessful guess 😣")
            attempts -= 1
    
    if attempts == 0:
        print("YOU LOSE 😥") 
        
    print(f"The word is {hidden_word.capitalize()}")

else:
    print("Goodbye")