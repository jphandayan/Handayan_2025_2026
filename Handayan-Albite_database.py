import json

FILE = "grade8_database.json"

def load_data():
    with open(FILE, "r") as file:
        return json.load(file)

def save_data(data):
    with open(FILE, "w") as file:
        json.dump(data, file, indent=4)

def display_students():
    data = load_data()
    for s in data["students"]:
        print(s["name"], "-", s["favorite_subject"], "-", s["age"], "-", s["favorite_artist"], "-", s["favorite_food"])

def add_student():
    data = load_data()
    
    name = input("Name: ")
    subject = input("Favorite Subject: ")
    age = int(input("Age: "))
    artist = input("Favorite Artist: ")
    food = input("Favorite Food: ")

    new_student = {
        "name": name,
        "favorite_subject": subject,
        "age": age,
        "favorite_artist": artist,
        "favorite_food": food
    }

    data["students"].append(new_student)
    save_data(data)
    print("Student added!")

def update_student():
    data = load_data()
    name = input("Enter name to update: ")

    for s in data["students"]:
        if s["name"] == name:
            s["favorite_subject"] = input("New Favorite Subject: ")
            s["age"] = int(input("New Age: "))
            s["favorite_artist"] = input("New Favorite Artist: ")
            s["favorite_food"] = input("New Favorite Food: ")
            save_data(data)
            print("Student updated!")
            return

    print("Student not found.")

def delete_student():
    data = load_data()
    name = input("Enter name to delete: ")

    for s in data["students"]:
        if s["name"] == name:
            data["students"].remove(s)
            save_data(data)
            print("Student deleted!")
            return

    print("Student not found.")

while True:
    print("\n1. Display Students")
    print("2. Add Student")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Choose: ")

    if choice == "1":
        display_students()
    elif choice == "2":
        add_student()
    elif choice == "3":
        update_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        break
    else:
        print("Invalid choice")
