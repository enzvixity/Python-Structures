
resources = []

resource_1 = {
    "title": "Dan's decomposition",
    "subject": "Computer Science",
    "difficulty": "Only Matheson can fail"
}

resource_2 = {
    "title": "Safdar's SQL",
    "subject": "Computer Science",
    "difficulty": "Hard"
}

resource_3 = {
    "title": "Asma's adventures",
    "subject": "Computer Science",
    "difficulty": "Impossible, Good Luck"
}

resource_4 = {
    "title": "James's Java Script",
    "subject": "Computer Science",
    "difficulty": "Easy"
}

resource_5 = {
    "title": "Saima's syntax",
    "subject": "Computer Science",
    "difficulty": "Medium"
}

resources.append(resource_1)
resources.append(resource_2)
resources.append(resource_3)
resources.append(resource_4)
resources.append(resource_5)


# Search menu
while True:
    print("1. Search by title")
    print("2. Search by subject")
    print("3. Search by difficulty")
    print("4. Display all resources")
    print("5. Exit")

    choice = input("Enter your choice (Number Only): ")

    if choice == "1":
        search = input("Enter a title to search for: ").lower()

        for resource in resources:
            if search in resource["title"].lower():
                print("\nTitle:", resource["title"])
                print("Subject:", resource["subject"])
                print("Difficulty:", resource["difficulty"])

    elif choice == "2":
        search = input("Enter a subject to search for: ").lower()

        for resource in resources:
            if search in resource["subject"].lower():
                print("\nTitle:", resource["title"])
                print("Subject:", resource["subject"])
                print("Difficulty:", resource["difficulty"])

    elif choice == "3":
        search = input("Enter a difficulty to search for: ").lower()

        for resource in resources:
            if search in resource["difficulty"].lower():
                print("\nTitle:", resource["title"])
                print("Subject:", resource["subject"])
                print("Difficulty:", resource["difficulty"])

    elif choice == "4":
        for resource in resources:
            print("\nTitle:", resource["title"])
            print("Subject:", resource["subject"])
            print("Difficulty:", resource["difficulty"])

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")
