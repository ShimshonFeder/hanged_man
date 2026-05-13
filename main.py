from random import randint

# Default words (subject programming)
WORDS = ["Algorithm", "Variable", "Function", "Loop", "Array",
        "Class", "Object", "Inheritance", "Debugging", "Compiler",
        "Repository", "Branch", "Deployment", "Framework", "Library",
        "Syntax", "Exception", "Interface", "Recursion", "Database"]

# Default attempts for user
attempts = 10
GUESSED = []

def show_menu():
    print("1. New Game\n"
          "2. Quit")
    
def reset_random_word():
    global WORDS
    random_num = randint(0, 19)
    return WORDS[random_num].lower()

def word_status(show_word: str, hidden: str, guess :str) ->str:
    char_list = list(show_word)
    for i, l in enumerate(hidden):
        if l == guess:
            char_list[i] = l
            
    return "".join(char_list)

def get_user_choice(msg):
    choice = None
    while choice not in ["1", "2"]:
        choice = input(msg)
    
        if choice == "1":
            return True
        elif choice == "2":
            return False
        else:
            print("Not valid choice, try again.")
            continue

def letter_already_guess(letter: str) ->bool:
    global GUESSED
    if letter in GUESSED:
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
        
    GUESSED.append(guess)
    return guess

print("Welcome to Hanged Man Game 🤩")

show_menu()
choice = get_user_choice("Please enter your choice: \n")

if choice:
    while attempts > 0:
        print(f"lat's play, you have {attempts} attempts")
        hidden_word = reset_random_word()
        fronted_word = "*" * len(hidden_word)

        user_guess = get_user_guess("Enter your guess:\n")

        if user_guess in hidden_word:
            fronted_word = word_status(fronted_word, hidden_word, user_guess)
  
        else:
            print("Unsuccessful guess 😣")
    
else:
    print("Goodbye")
