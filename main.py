from Student_info import student_info, display_student_table
from calculation import calculate_results
from upload_data import update_data


def show_menu():
    print("\n" + "=" * 40)
    print("     STUDENT MANAGEMENT SYSTEM")
    print("=" * 40)
    print("1. Search Student Profile")
    print("2. Calculate Student Result & Grade")
    print("3. View All Students Table")
    print("4. Create new user")
    print("5. Exit")
    print("=" * 40)


def main():
    while True:
        show_menu()
        try:
            choice = input("Enter your choice (1-5): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting Student Management System. Goodbye!")
            break

        if choice == "1":
            if student := student_info():
                marks = student["marks"]
                print("\n" + "=" * 90)
                print(
                    f"{'Name':<25} {'Data_Structure':<16} {'Operating_System':<18} "
                    f"{'IT':<8} {'Math':<8} {'C':<8}"
                )
                print("=" * 90)
                print(
                    f"{student['name']:<25} {marks['Data_Structure']:<16} "
                    f"{marks['Operating_System']:<18} {marks['Information_Technology']:<8} "
                    f"{marks['Math']:<8} {marks['C']:<8}"
                )
                print("=" * 90)
                break
        elif choice == "2":
            calculate_results()
            break
        elif choice == "3":
            display_student_table()
        elif choice == "4":
            update_data()
            print("New user was created successfully welcome")
            break
        elif choice == "5":
            print("Exiting Student Management System. Goodbye!")
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 5.")


if __name__ == "__main__":
    main()
