import csv


def read_attendance():
    try:
        with open('attendance.csv', mode='r') as file:
            reader = csv.reader(file)
            print("\n--- Attendance Records ---")
            for row in reader:
                print(f"{row[0]:<10} {row[1]:<15} {row[2]}")
    except FileNotFoundError:
        print("File not found.")

read_attendance()
