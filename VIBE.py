# Faith Ferguson
# CIS261
# WK10 VIBE Coding
# Student Grade Calculator

import os

DATA_FILE = "student_grades.txt"

# Using Option A: list of dictionaries for student records.
# Each record has keys: 'name', 'id', 'test1', 'test2', 'test3', 'average', 'grade'


def load_students():
    students = []
    if not os.path.exists(DATA_FILE):
        return students
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                parts = line.split("|")
                if len(parts) != 7:
                    print(f"Skipping invalid record: {line}")
                    continue
                name, student_id, test1, test2, test3, average, grade = parts
                try:
                    students.append({
                        "name": name,
                        "id": student_id,
                        "test1": float(test1),
                        "test2": float(test2),
                        "test3": float(test3),
                        "average": float(average),
                        "grade": grade,
                    })
                except ValueError:
                    print(f"Skipping corrupt record: {line}")
    except OSError as err:
        print(f"Error loading {DATA_FILE}: {err}")
    return students


def save_students(students):
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            for student in students:
                file.write(
                    f"{student['name']}|{student['id']}|{student['test1']:.2f}|"
                    f"{student['test2']:.2f}|{student['test3']:.2f}|{student['average']:.2f}|"
                    f"{student['grade']}\n"
                )
    except OSError as err:
        print(f"Error saving {DATA_FILE}: {err}")


def calculate_average(test1, test2, test3):
    return round((test1 + test2 + test3) / 3.0, 2)


def determine_grade(average):
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def format_score(value):
    return f"{value:.2f}"


def get_score(prompt_text):
    while True:
        user_input = input(prompt_text).strip()
        if user_input.upper() == "ESC":
            return None
        try:
            value = float(user_input)
        except ValueError:
            print("Invalid input. Enter a number between 0 and 100, or ESC to cancel.")
            continue
        if value < 0 or value > 100:
            print("Score must be between 0 and 100.")
            continue
        return value


def add_student(students):
    print("\nAdd New Student Record")
    print("Enter ESC at any prompt to return to the menu.")
    name = input("Student name: ").strip()
    if name.upper() == "ESC" or not name:
        return
    student_id = input("Student ID: ").strip()
    if student_id.upper() == "ESC" or not student_id:
        return

    test1 = get_score("Test 1 score: ")
    if test1 is None:
        return
    test2 = get_score("Test 2 score: ")
    if test2 is None:
        return
    test3 = get_score("Test 3 score: ")
    if test3 is None:
        return

    average = calculate_average(test1, test2, test3)
    grade = determine_grade(average)

    students.append({
        "name": name,
        "id": student_id,
        "test1": test1,
        "test2": test2,
        "test3": test3,
        "average": average,
        "grade": grade,
    })
    save_students(students)
    print(f"{name} has been added with average {average:.2f} and grade {grade}.")


def display_students(students):
    if not students:
        print("\nNo student records available.")
        return
    print("\nStudent Records")
    print("-" * 78)
    print(f"{'Name':<20} {'ID':<10} {'Test 1':>7} {'Test 2':>7} {'Test 3':>7} {'Average':>9} {'Grade':>7}")
    print("-" * 78)
    for s in students:
        print(
            f"{s['name']:<20} {s['id']:<10} {format_score(s['test1']):>7} "
            f"{format_score(s['test2']):>7} {format_score(s['test3']):>7} "
            f"{format_score(s['average']):>9} {s['grade']:>7}"
        )
    print("-" * 78)


def display_statistics(students):
    if not students:
        print("\nNo student data to calculate statistics.")
        return
    averages = [s['average'] for s in students]
    highest = max(averages)
    lowest = min(averages)
    class_avg = round(sum(averages) / len(averages), 2)
    print("\nClass Statistics")
    print(f"Highest average: {highest:.2f}")
    print(f"Lowest average:  {lowest:.2f}")
    print(f"Class average:   {class_avg:.2f}")


def search_student(students):
    if not students:
        print("\nNo student records available to search.")
        return
    search_term = input("Enter student name to search: ").strip()
    if not search_term or search_term.upper() == "ESC":
        return
    results = [s for s in students if search_term.lower() in s['name'].lower()]
    if not results:
        print(f"No students found matching '{search_term}'.")
        return
    print(f"\nFound {len(results)} student(s):")
    print("-" * 78)
    print(f"{'Name':<20} {'ID':<10} {'Test 1':>7} {'Test 2':>7} {'Test 3':>7} {'Average':>9} {'Grade':>7}")
    print("-" * 78)
    for s in results:
        print(
            f"{s['name']:<20} {s['id']:<10} {format_score(s['test1']):>7} "
            f"{format_score(s['test2']):>7} {format_score(s['test3']):>7} "
            f"{format_score(s['average']):>9} {s['grade']:>7}"
        )
    print("-" * 78)


def print_menu():
    print("\nStudent Grade Calculator")
    print("1. Add new student record")
    print("2. Display all students")
    print("3. Class statistics")
    print("4. Search by student name")
    print("5. Exit (or type ESC)")


def main():
    students = load_students()
    if students:
        print(f"Loaded {len(students)} record(s) from {DATA_FILE}.")
    else:
        print("No existing student records found.")

    while True:
        print_menu()
        choice = input("Select an option: ").strip()
        if choice.upper() == "ESC":
            print("Exiting program.")
            break
        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            display_statistics(students)
        elif choice == "4":
            search_student(students)
        elif choice == "5":
            print("Exiting program.")
            break
        else:
            print("Please choose a valid menu option.")

    save_students(students)


if __name__ == "__main__":
    main()
