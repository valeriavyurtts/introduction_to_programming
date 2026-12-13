def show_menu():
    print("1. Show all games")
    print("2. Search games by title")
    print("0. Exit")


def main():
    while True:
        show_menu()
        choice = input("Choose an option: ")

        match choice:
            case "1":
                print("Showing all the games...")
            case "2":
                print("Searching for a game...")
            case "0":
                print("Goodbye!")
                break
            case _:
                print("Invalid option.")


main()