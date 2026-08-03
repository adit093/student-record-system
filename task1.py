"""
Student Record Management System (using tuples)
=================================================
Each student record is stored as an immutable tuple:
    (roll_no, name, age, course, marks)

Since tuples are immutable, "editing" a record means creating a
new tuple and replacing the old one in the records list.
"""

records = []  # list of tuples: (roll_no, name, age, course, marks)


def find_index_by_roll(roll_no):
    """Return the index of a record with the given roll_no, or -1 if not found."""
    for i, record in enumerate(records):
        if record[0] == roll_no:
            return i
    return -1


def add_student():
    roll_no = input("Enter Roll No: ").strip()

    if find_index_by_roll(roll_no) != -1:
        print(f"⚠️  A student with Roll No '{roll_no}' already exists.\n")
        return

    name = input("Enter Name: ").strip()

    try:
        age = int(input("Enter Age: ").strip())
        marks = float(input("Enter Marks: ").strip())
    except ValueError:
        print("⚠️  Age must be an integer and Marks must be a number.\n")
        return

    course = input("Enter Course: ").strip()

    # Create an immutable tuple record
    student = (roll_no, name, age, course, marks)
    records.append(student)
    print(f"✅ Student '{name}' added successfully.\n")


def view_students():
    if not records:
        print("📭 No student records found.\n")
        return

    print("\n" + "-" * 80)
    print(f"{'Roll No':<10}{'Name':<20}{'Age':<6}{'Course':<20}{'Marks':<8}")
    print("-" * 80)
    for r in records:
        roll_no, name, age, course, marks = r
        print(f"{roll_no:<10}{name:<20}{age:<6}{course:<20}{marks:<8}")
    print("-" * 80 + f"\nTotal Students: {len(records)}\n")


def search_student():
    roll_no = input("Enter Roll No to search: ").strip()
    index = find_index_by_roll(roll_no)

    if index == -1:
        print(f"❌ No student found with Roll No '{roll_no}'.\n")
        return

    roll_no, name, age, course, marks = records[index]
    print("\n🔎 Student Found:")
    print(f"  Roll No : {roll_no}")
    print(f"  Name    : {name}")
    print(f"  Age     : {age}")
    print(f"  Course  : {course}")
    print(f"  Marks   : {marks}\n")


def update_student():
    roll_no = input("Enter Roll No to update: ").strip()
    index = find_index_by_roll(roll_no)

    if index == -1:
        print(f"❌ No student found with Roll No '{roll_no}'.\n")
        return

    old_record = records[index]
    print(f"Current record: {old_record}")
    print("Leave a field blank to keep the current value.\n")

    name = input(f"New Name [{old_record[1]}]: ").strip() or old_record[1]

    age_input = input(f"New Age [{old_record[2]}]: ").strip()
    age = int(age_input) if age_input else old_record[2]

    course = input(f"New Course [{old_record[3]}]: ").strip() or old_record[3]

    marks_input = input(f"New Marks [{old_record[4]}]: ").strip()
    marks = float(marks_input) if marks_input else old_record[4]

    # Tuples are immutable -> build a new tuple and replace the old one
    updated_record = (roll_no, name, age, course, marks)
    records[index] = updated_record
    print("✅ Record updated successfully.\n")


def delete_student():
    roll_no = input("Enter Roll No to delete: ").strip()
    index = find_index_by_roll(roll_no)

    if index == -1:
        print(f"❌ No student found with Roll No '{roll_no}'.\n")
        return

    removed = records.pop(index)
    print(f"🗑️  Deleted record: {removed}\n")


def sort_students():
    if not records:
        print("📭 No student records found.\n")
        return

    print("Sort by: 1. Name  2. Marks  3. Age")
    choice = input("Enter choice: ").strip()

    key_map = {"1": 1, "2": 4, "3": 2}
    key_index = key_map.get(choice)

    if key_index is None:
        print("⚠️  Invalid choice.\n")
        return

    records.sort(key=lambda r: r[key_index])
    print("✅ Records sorted.\n")
    view_students()


def class_statistics():
    if not records:
        print("📭 No student records found.\n")
        return

    all_marks = tuple(r[4] for r in records)  # tuple of marks
    avg = sum(all_marks) / len(all_marks)
    highest = max(records, key=lambda r: r[4])
    lowest = min(records, key=lambda r: r[4])

    print("\n📊 Class Statistics:")
    print(f"  Average Marks : {avg:.2f}")
    print(f"  Highest Scorer: {highest[1]} ({highest[4]} marks)")
    print(f"  Lowest Scorer : {lowest[1]} ({lowest[4]} marks)\n")


def show_menu():
    print("=" * 40)
    print("   STUDENT RECORD MANAGEMENT SYSTEM")
    print("=" * 40)
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Sort Students")
    print("7. Class Statistics")
    print("8. Exit")
    print("=" * 40)


def main():
    actions = {
        "1": add_student,
        "2": view_students,
        "3": search_student,
        "4": update_student,
        "5": delete_student,
        "6": sort_students,
        "7": class_statistics,
    }

    while True:
        show_menu()
        choice = input("Enter your choice (1-8): ").strip()

        if choice == "8":
            print("👋 Exiting Student Record Management System. Goodbye!")
            break

        action = actions.get(choice)
        if action:
            action()
        else:
            print("⚠️  Invalid choice. Please try again.\n")


if __name__ == "__main__":
    main()