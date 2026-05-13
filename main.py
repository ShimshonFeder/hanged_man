from random import randint

# Default words (subject programming)
WORDS = ["Algorithm", "Variable", "Function", "Loop", "Array",
        "Class", "Object", "Inheritance", "Debugging", "Compiler",
        "Repository", "Branch", "Deployment", "Framework", "Library",
        "Syntax", "Exception", "Interface", "Recursion", "Database"]

# Default attempts for user
ATTEMPTS = 10
GUESSED = []

def show_menu():
    print("1. New Game\n"
          "2. Quit")
    
def reset_random_word():
    global WORDS
    random_num = randint(0, 19)
    return WORDS[random_num]

def word_status(hidden: str, guess :str) ->str:
    word_show = ["*" for _ in hidden]
    for i, l in enumerate(hidden):
        if l == guess:
            word_show[i] == l
    
    return word_show

def get_user_choice():
    choice = None
    while choice not in ["1", "2"]:
        choice = input("Please enter your choice: ")
    
        if choice == "1":
            return True
        elif choice == "2":
            return False
        else:
            print("Not valid choice, try again.")
            continue

print("Welcome to Hanged Man Game 🤩")

show_menu()
choice = get_user_choice()

if choice:
    print(f"lat's play, you have {ATTEMPTS} attempts")
    hidden_word = reset_random_word()
    print(hidden_word)

else:
    print("Goodbye")
