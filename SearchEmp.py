import csv


def search_employee():
    search_id = input("Enter Employee ID to search: ")
    found = False
    try:
        with open('attendance.csv', mode='r') as file:
            reader = csv.reader(file)
            next(reader) # Skip header
            for row in reader:
                if row[0] == search_id:
                    print(f"Record Found: ID={row[0]}, Name={row[1]}, Status={row[2]}")
                    found = True
                    break
        if not found:
            print("Employee record not found.")
    except FileNotFoundError:
        print("File not found.")

search_employee()
