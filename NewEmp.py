import csv


def append_attendance():
    empid = input("Enter Employee ID to add: ")
    name = input("Enter Name: ")
    status = input("Enter Status (Present/Absent): ")

    with open('attendance.csv', mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([empid, name, status])
    print("Record added successfully.")


append_attendance()
