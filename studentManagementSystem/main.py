from operations import *
def menu():
    print("\n---Student Management System---")
    print("1. Add Student")
    print("2. View Student")
    print("3. Search Student")
    print("4. update Student")
    print("5. Remove Student")
    print("6. Exit")

while True:
    menu()
    Choice=int(input("Enter the Choice: "))

    if Choice==1:
        addStudent()
    elif Choice==2:
        viewStudent()
    elif Choice==3:
        searchStudent()
    elif Choice==4:
        updateStudent()
    elif Choice==5:
        deleteStudent()
    elif Choice==6:
        print("Exit")
        break