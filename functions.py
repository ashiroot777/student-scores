import csv
import os
import matplotlib.pyplot as plt


# ---------------- ADD STUDENT ----------------

def add_student():
    filename = input("Enter file name (without .csv): ").strip()
    if not filename.endswith(".csv"):
        filename += ".csv"

    file_exists = os.path.exists(filename)

    name = input("Enter student name: ")
    srn = input("Enter SRN: ")

    marks = []
    for i in range(1, 6):
        while True:
            mark = input(f"Enter marks for subject {i}: ")
            if mark.isdigit() and 0 <= int(mark) <= 100:
                marks.append(mark)
                break
            else:
                print("Invalid marks! Enter a number between 0 and 100.")

    with open(filename, 'a', newline='') as fh:
        writer = csv.writer(fh)

        # write header only if file does not exist
        if not file_exists:
            writer.writerow(["name", "srn", "s1", "s2", "s3", "s4", "s5"])

        writer.writerow([name, srn] + marks)

    print("Student data saved successfully!")


# ---------------- CALCULATIONS ----------------

def calc_avg(user_filename):
    d = {}

    with open(user_filename, 'r', encoding='utf-8', errors='ignore') as fh:
        csv_r = csv.reader(fh)
        next(csv_r)  # skip header

        for row in csv_r:
            try:
                total = sum(map(int, row[2:7]))
                avg = total / 5
                d[row[0]] = avg
            except:
                # skip invalid rows
                pass

    return d


def class_avg(d):
    return sum(d.values()) / len(d) if d else 0


def top_3(d):
    sorted_students = sorted(d.items(), key=lambda x: x[1], reverse=True)

    print("\nTop 3 students:")
    for i in range(min(3, len(sorted_students))):
        print(f"Rank {i+1}: {sorted_students[i][0]} → {sorted_students[i][1]:.2f}")


def bottom_3(d):
    sorted_students = sorted(d.items(), key=lambda x: x[1])

    print("\nBottom 3 students:")
    for i in range(min(3, len(sorted_students))):
        print(f"Rank {i+1}: {sorted_students[i][0]} → {sorted_students[i][1]:.2f}")


def above_avg(d):
    avg = class_avg(d)
    return {student: d[student] for student in d if d[student] > avg}


def below_avg(d):
    avg = class_avg(d)
    return {student: d[student] for student in d if d[student] < avg}


# ---------------- TOTAL MARKS ----------------

def calc_total_marks(user_filename):
    totals = []

    with open(user_filename, 'r', encoding='utf-8', errors='ignore') as fh:
        csv_r = csv.reader(fh)
        next(csv_r)

        for row in csv_r:
            try:
                totals.append(sum(map(int, row[2:7])))
            except:
                pass

    return totals


# ---------------- GRAPH ----------------

def plot_students_vs_total(user_filename):
    totals = calc_total_marks(user_filename)

    # total marks out of 500
    bins = [(0,100), (101,200), (201,300), (301,400), (401,500)]

    x_vals = []
    y_vals = []

    for low, high in bins:
        count = sum(1 for t in totals if low <= t <= high)
        midpoint = (low + high) / 2
        x_vals.append(midpoint)
        y_vals.append(count)

    plt.bar(x_vals, y_vals, width=80)
    plt.xlabel("Total Marks")
    plt.ylabel("Number of Students")
    plt.title("Number of Students vs Total Marks")
    plt.yticks(range(0, max(y_vals) + 1 if y_vals else 1))
    plt.grid(axis='y')
    plt.show()
