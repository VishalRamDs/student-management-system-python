#Business Logic Here
from data import Students

def addStudent():
    roll=input("Enter roll: ")
    name=input("Enter name: ")
    file=open("student.txt","a")
    file.write(f"{roll},{name}\n")
    file.close()
    print("1 record added")

def viewStudent():
    file=open("student.txt","r")
    info=file.readlines()
    for i in info:
        print(i)
    file.close()

def searchStudent():
    roll=(input("Enter roll number to search: "))
    file=open("student.txt","r")
    for line in file:
        data = line.strip().split(",")
        if data[0]==roll:
            print(f"Roll:{data[0]}")
            print(f"Name:{data[1]}")
            file.close()
            return
    print("Student not found")
    file.close()

def updateStudent():
    roll = input("Enter roll no to update: ")
    file = open("student.txt", "r")
    lines = file.readlines()
    file.close()

    found = False
    file = open("student.txt", "w")

    for line in lines:
        data = line.strip().split(",")
        if data[0] == roll:
            newName = input("Enter new name: ")
            data[1] = newName
            found = True
        file.write(",".join(data) + "\n")

    file.close()

    if found:
        print("Updated successfully")
    else:
        print("Student not found")

def deleteStudent():
    roll = input("Enter roll no to delete: ")
    file = open("student.txt", "r")
    lines = file.readlines()
    file.close()

    found = False

    file = open("student.txt", "w")
    for line in lines:
        data = line.strip().split(",")
        if data[0] == roll:
            found = True
            continue

        file.write(",".join(data) + "\n")
    file.close()

    if found:
        print("Student deleted successfully")
    else:
        print("Student not found")

