import json

FILE = "database.json"

def load_file():
    with open(FILE, "r") as f:
        return json.load(f)

def save_file(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)


# ----------------
# READ FUNCTIONS
# ----------------

def chips_snacks():
    data = load_file()
    print("Snacks in 'chips' category:")
    for snack in data["snacks"]:
        if snack["category"] == "chips":
            print(snack)


def sales_grade10():
    data = load_file()

    grade10_ids = []
    for s in data["students"]:
        if s["grade_level"] == 10:
            grade10_ids.append(s["student_id"])

    print("Sales made by Grade 10 students:")
    for sale in data["sales"]:
        if sale["student_id"] in grade10_ids:
            print(sale)


def total_snacks_sold():
    data = load_file()
    total = 0

    for sale in data["sales"]:
        total += sale["quantity"]

    print("Total snacks sold:", total)


# ----------------
# UPDATE FUNCTIONS
# ----------------

def change_snack_price(snack_id, new_price):
    data = load_file()

    for snack in data["snacks"]:
        if snack["snack_id"] == snack_id:
            snack["price"] = new_price

    save_file(data)


def update_grade(student_id, new_grade):
    data = load_file()

    for s in data["students"]:
        if s["student_id"] == student_id:
            s["grade_level"] = new_grade

    save_file(data)


def correct_quantity(sale_id, new_quantity):
    data = load_file()

    for sale in data["sales"]:
        if sale["sale_id"] == sale_id:
            sale["quantity"] = new_quantity

    save_file(data)


# ----------------
# DELETE FUNCTIONS
# ----------------

def remove_snack(snack_id):
    data = load_file()
    data["snacks"] = [s for s in data["snacks"] if s["snack_id"] != snack_id]
    save_file(data)


def remove_student(student_id):
    data = load_file()
    data["students"] = [s for s in data["students"] if s["student_id"] != student_id]
    save_file(data)


def remove_sale(sale_id):
    data = load_file()
    data["sales"] = [s for s in data["sales"] if s["sale_id"] != sale_id]
    save_file(data)


# ----------------
# REPORT FUNCTIONS
# ----------------

def most_popular_snack():
    data = load_file()

    counts = {}

    for sale in data["sales"]:
        snack = sale["snack_id"]
        counts[snack] = counts.get(snack, 0) + sale["quantity"]

    best = max(counts, key=counts.get)

    for snack in data["snacks"]:
        if snack["snack_id"] == best:
            print("Most popular snack:", snack["name"])


def grade_spends_most():
    data = load_file()
    spending = {}

    for sale in data["sales"]:
        student_id = sale["student_id"]
        price = sale["total_price"]

        for s in data["students"]:
            if s["student_id"] == student_id:
                grade = s["grade_level"]
                spending[grade] = spending.get(grade, 0) + price

    best = max(spending, key=spending.get)
    print("Grade that spends the most:", best)


def day_most_sales():
    data = load_file()

    days = {}

    for sale in data["sales"]:
        day = sale["day"]
        days[day] = days.get(day, 0) + 1

    best = max(days, key=days.get)
    print("Day with most sales:", best)


def student_most_purchases():
    data = load_file()
    purchases = {}

    for sale in data["sales"]:
        sid = sale["student_id"]
        purchases[sid] = purchases.get(sid, 0) + sale["quantity"]

    best = max(purchases, key=purchases.get)

    for s in data["students"]:
        if s["student_id"] == best:
            print("Student with most purchases:", s["name"])


def average_spent():
    data = load_file()

    total = 0
    count = 0

    for sale in data["sales"]:
        total += sale["total_price"]
        count += 1

    print("Average spent per sale:", total / count)

most_popular_snack()
grade_spends_most()
day_most_sales()
student_most_purchases()
average_spent()
    
