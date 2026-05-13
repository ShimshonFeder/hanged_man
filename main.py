from random import choice

# Default words (subject programming)
WORDS = ["Algorithm", "Variable", "Function", "Loop", "Array",
        "Class", "Object", "Inheritance", "Debugging", "Compiler",
        "Repository", "Branch", "Deployment", "Framework", "Library",
        "Syntax", "Exception", "Interface", "Recursion", "Database"]

def show_menu():
    print("1. New Game\n"
          "2. Quit")
    
def pick_random_word():
    return choice(WORDS).lower()

def get_menu_choice(msg):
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

def is_letter_already_guess(letter: str, list_guessed) ->bool:
    if letter in list_guessed:
        return True
    
    return False

def is_valid_letter(letter: str) ->bool:
    if not ("a" <= letter <= "z"):
        return False
    return True

def get_user_guess(msg, guess_list: list) ->str:
    guess = None
    while not isinstance(guess, str):
        guess = input(msg).lower()

        if guess == "quit":
            return "quit"
        
        elif not is_valid_letter(guess):
            print("Not valid guess, try again.")
            guess = None
            continue

        elif is_letter_already_guess(guess, guess_list):
            print("You already guess it, try again.")
            guess = None
            continue

        elif len(guess) > 1:
            print("Please enter one letter")
            guess = None
            continue
      
        else:
            break
        
    return guess

def show_status_game(state_game):
    print(f"\n| Status Word: {" ".join(state_game["visible_word"]).capitalize()}\n"
          f"| Attempts left: {state_game["attempts"]}\n"
          f"| Letter already guessed: {"-".join(state_game["guess_list"])}\n")
    
def check_lose(attempts: int) ->bool:
    return attempts < 0

def check_win(visible_word: str, hidden_word: str) ->bool:
    return "".join(visible_word) == hidden_word

def show_result(visible_word: str, hidden_word: str, attempts: int):
    
    if check_win(visible_word, hidden_word):
        print("🎉 YOU WIN 🎉")
    
    elif check_lose(attempts):
        print("YOU LOSE 😥") 
    
    print(f"The word is {hidden_word.capitalize()}")
    
def reveal_matched_letters(state_game, user_seuss) -> str:
    for i, l in enumerate(state_game["hidden_word"]):
        if l == user_seuss:
            state_game["visible_word"][i] = l
            
    return state_game

def process_guess(guess_user: str, state_game: dict):
    if guess_user in state_game["hidden_word"]:
        reveal_matched_letters(state_game, guess_user)
    else:
        print("Unsuccessful guess 😣")
        state_game["guess_list"].append(guess_user)
        state_game["attempts"] -= 1
    
    return state_game
        
def init_game():
    attempts = 10
    guess_list = []
    hidden_word = pick_random_word()
    visible_word = ["_"] * len(hidden_word)

    return {"attempts": attempts,
            "guess_list": guess_list,
            "hidden_word": hidden_word,
            "visible_word": visible_word}

def start_game():
    state_game = init_game()
    
    while not check_lose(state_game["attempts"]):
        show_status_game(state_game)
        user_guess = get_user_guess("Enter your guess (for exit enter 'quit'):\n", state_game["guess_list"])

        if user_guess == "quit":
            break

        process_guess(user_guess, state_game)
        if check_win(state_game["visible_word"], state_game["hidden_word"]):
            break

    show_result(state_game["visible_word"], state_game["hidden_word"], state_game["attempts"])
   
def main():

    print("Welcome to Hanged Man Game 🤩")
    show_menu()

    user_choice = get_menu_choice("Please enter your choice: \n")

    if user_choice:
        print(f"lat's play")
        start_game()

    print("Goodbye")

if __name__ == "__main__":
    main()