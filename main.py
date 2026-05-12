
# Default words (subject programming)
WORDS = ["Algorithm", "Variable", "Function", "Loop", "Array",
        "Class", "Object", "Inheritance", "Debugging", "Compiler",
        "Repository", "Branch", "Deployment", "Framework", "Library",
        "Syntax", "Exception", "Interface", "Recursion", "Database"]

# Default attempts for user
ATTEMPTS = 10

def show_menu():
    print("1. New Game\n"
          "2. Quit")
    

print("Welcome to Hanged Man Game 🤩")

while True:
    show_menu()
    choice = input("Please enter your choice: ")

    if choice not in ["1", "2"]:
        print("Not a valid choice, try again.")
        continue

    elif choice == "2":
        print("Goodbye")
        break

    print("Lat's play")
    break


