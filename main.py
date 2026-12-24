from Student_info import student_info, display_student_table
from calculations import calculate_results


def show_menu():
    print("\n" + "=" * 40)
    print("     STUDENT MANAGEMENT SYSTEM")
    print("=" * 40)
    print("1. Search Student Profile")
    print("2. Calculate Student Result & Grade")
    print("3. View All Students Table")
    print("4. Exit")
    print("=" * 40)


def main():
    while True:
        show_menu()
        try:
            choice = input("Enter your choice (1-4): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting Student Management System. Goodbye!")
            break

        if choice == "1":
            student = student_info()
            if student:
                marks = student["marks"]
                print("\n" + "=" * 90)
                print(
                    f"{'Name':<25} {'Data_Structure':<16} {'Operating_System':<18} "
                    f"{'IT':<8} {'Math':<8} {'C':<8}"
                )
                print("=" * 90)
                print(
                    f"{student['name']:<25} {marks['Data_Structure']:<16} "
                    f"{marks['Operating_System']:<18} {marks['Information_technology']:<8} "
                    f"{marks['Math']:<8} {marks['C']:<8}"
                )
                print("=" * 90)

        elif choice == "2":
            calculate_results()

        elif choice == "3":
            display_student_table()

        elif choice == "4":
            print("Exiting Student Management System. Goodbye!")
            break

        else:
            print("Invalid choice! Please enter a number between 1 and 4.")


if __name__ == "__main__":
    main()
