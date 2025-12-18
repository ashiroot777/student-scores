import csv
from functions import *
import os

while True:
    choice = int(input(
        "\nWelcome! what do you want me to do for you today?"
        "\n1. Add student records"
        "\n2. Calculate statistics for student records"
        "\n3. Exit the program"
        "\nEnter your choice here: "
    ))

    if choice == 3:
        print("Exiting program...")
        break

    elif choice == 1:
        add_student()

    elif choice == 2:
        user_filename = input('Enter file name (without .csv): ').strip()
        user_filename = user_filename + '.csv'

        file_exists = os.path.exists(user_filename)

        if not file_exists:
            print('File does not exist!')

        else:
            d = calc_avg(user_filename)

            menu = int(input(
                "\nWhat calculation do you want to perform?\n"
                "1. Calculate average of students\n"
                "2. Calculate class average\n"
                "3. Calculate top 3 students\n"
                "4. Calculate bottom 3 students\n"
                "5. Calculate students above average\n"
                "6. Calculate students below average\n"
                "7. Plot graph between marks and students\n"
                "Enter your choice here: "
            ))

            if menu == 1:
                print("\nStudent averages:")
                for student in d:
                    print(student, "=", d[student])

            elif menu == 2:
                print("\nClass average =", class_avg(d))

            elif menu == 3:
                top_3(d)

            elif menu == 4:
                bottom_3(d)

            elif menu == 5:
                print("\nStudents above class average:")
                for student in above_avg(d):
                    print(student)

            elif menu == 6:
                print("\nStudents below class average:")
                for student in below_avg(d):
                    print(student)

            elif menu == 7:
                print("\nThe marks vs number of students graph is displayed:")
                plot_students_vs_total(user_filename)

            else:
                print("Invalid choice. Try again.")

    else:
        print('Invalid choice. Try again!')
