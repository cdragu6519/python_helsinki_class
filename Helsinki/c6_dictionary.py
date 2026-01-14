def dictionary_program():
    dictionary = {}

    while True:
        print(" Add word: 1, Search: 2, Quit: 3")
        choice = input("Function: ")

        if choice == "1":
            finnish_word = input("The word in Finnish: ")
            english_word = input("The word in English: ")
            dictionary[finnish_word.lower()] = english_word.lower()

            print("Dictionary entry added")

        elif choice == "2":
            search_word = input("Enter the Finnish word to search: ")
            if search_word.lower() in dictionary:
                print(f"The english equivalent is: {dictionary[search_word.lower()]}")
            else:
                print("Word not found in dictionary")
        elif choice == "3":
            print("Bye!")
            break
    return dictionary


dictionary_program()
