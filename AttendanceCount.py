import csv


def count_absentees():
    count = 0
    try:
        with open('attendance.csv', mode='r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                if row['Status'].strip().lower() == 'absent':
                    count += 1
        print(f"\nTotal number of employees marked as Absent: {count}")
    except FileNotFoundError:
        print("File not found.")

count_absentees()
