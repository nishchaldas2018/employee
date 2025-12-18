import csv


def create_attendance():
    header = ['EmpID', 'Name', 'Status']
    # Initial data for 2025 records
    data = [
        ['E101', 'Alice', 'Present'],
        ['E102', 'Bob', 'Absent'],
        ['E103', 'Charlie', 'Present']
    ]

    with open('attendance.csv', mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(header)
        writer.writerows(data)
    print("attendance.csv created with initial records.")


create_attendance()
