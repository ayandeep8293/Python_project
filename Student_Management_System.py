student  = []
def add_student():
    name = input("Enter your name: ")
    roll = input("Enter your roll no: ")
    marks = input("Enter your marks: ")
    student.append({"name": name, "roll_no": roll, "marks": marks})
    print("Student add successfully")

def view_students():
    for s in student:
        print(s)

while True:
    print("\n1. add 2. view 3. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        break
    else:
        print("Invalid Choice")
