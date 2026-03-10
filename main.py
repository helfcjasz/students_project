import csv
import os

def clear_screen():
    os.system('cls')

def loadGroups(directory):
    groups = {}
    try:
        files = os.listdir(directory)
        for file in files:
            if file.endswith('.csv'):
                group_name = file.replace('.csv', '')
                groups[group_name] = os.path.join(directory, file)
    except FileNotFoundError:
        print(f"Directory {directory} not found.")
    return groups


def readFromFile(filename):
    lstStud = []
    try:
        with open(filename, 'r', encoding= 'cp1251') as file:
            reader = csv.reader(file, delimiter=';')
            for row in reader:
                lstStud.append(row)
    except FileNotFoundError:
        print(f"File {filename} not found")

    return lstStud

def printStudents(lstStud):
    for student in lstStud:
         print(f"{student[0]:15} {student[1]:10} {student[2]:2} ")



def rewriteNewFile(filename, students):
    if not isinstance(students[0], list):
        students = [students]
    with open(filename, 'w', encoding= 'cp1251', newline="") as file:
        writer = csv.writer(file, delimiter=';')
        writer.writerows(students)


def addStudent(filename, newStudent):
    with open(filename, 'a', encoding= 'cp1251', newline="") as file:
        writer = csv.writer(file, delimiter=';')
        writer.writerow(newStudent)

def findFileInDirectory(path, filename):
    path = os.path.join(path, filename)

    if os.path.exists(path):
        return True
    else: return False



def searchStudentFromFile(filename, surname, name):
    found = False
    try:
        with open(filename, 'r', encoding= 'cp1251') as file:
            reader = csv.reader(file, delimiter=';')
            for row in reader:
                if row[0].lower() == surname.lower() and row[1].lower() == name.lower():
                    print(f"Found in file {filename}: {row[0]} {row[1]} {row[2]}")
                    found = True
                    break
            if not found:
                print("Student not found in this file")
    except FileNotFoundError:
        print(f"File {filename} not found")



def sortByMarks(filename):
    lstStud = readFromFile(filename)

    lstStud.sort(key=lambda student: int(student[2]), reverse=True)

    return lstStud



directory = r'F:\універ\groupsForPY'




while True:
    groups = loadGroups(directory)
    print("1 - show students")
    print("2 - new group")
    print("3 - add new student")
    print("4 - find file in directory")
    print("5 - find students in group")
    print("6 - sort students in group by mark")
    print("0 - exit")
    choice = int(input("Enter your choice: "))


    match choice:
        case 1:
            print("* "*3, "SHOWING STUDENTS ", "* " *3)
            group_list = list(groups.keys())

            for i, name in enumerate(group_list, 1):
                print(f"{i} - {name}")
            a = int(input("Select group: ")) - 1
            if 0 <= a < len(group_list):
                selected_group_name = group_list[a]
                path = groups[selected_group_name]
                printStudents(readFromFile(path))
            else:
                print("Invalid choice")

        case 2:
            print("* " * 3, "CREATING NEW GROUP ", "* " * 3)
            nameOfGroup = input("Enter name of group: ")
            path = f"F:\\універ\\groupsForPY\\{nameOfGroup}.csv"
            groups[nameOfGroup] = path
            surname = input("Enter surname: ")
            name = input("Enter name: ")
            mark = input("Enter mark: ")
            rewriteNewFile(path, [[surname, name, mark]])

        case 3:
            print("* " * 3, "ADDING NEW STUDENT ", "* " * 3)
            group_list = list(groups.keys())
            for i, name in enumerate(group_list, 1):
                print(f"{i} - {name}")

            a = int(input("Select group: ")) - 1
            if 0 <= a < len(group_list):
                selected_group_name = group_list[a]
                path = groups[selected_group_name]
                surname = input("Enter surname: ")
                name = input("Enter name: ")
                mark = input("Enter mark: ")
                addStudent(path, [surname, name, mark])
            else: print("Invalid choice")

        case 4:
            print("* " * 3, "SEARCHING FILE IN DIRECTORY ", "* " * 3)
            nameOfFile = input("Enter name of file (name.csv): ")
            if findFileInDirectory(directory, nameOfFile):
                print("File found")
            else: print("File not found")

        case 5:
            print("* " * 3, "SEARCHING STUDENT ", "* " * 3)
            group_list = list(groups.keys())
            for i, name in enumerate(group_list, 1):
                print(f"{i} - {name}")

            a = int(input("Select group: ")) - 1
            if 0 <= a < len(group_list):
                selected_group_name = group_list[a]
                path = groups[selected_group_name]
                name = input("Enter name of student: ")
                sur = input("Enter surname of student: ")
                searchStudentFromFile(path, sur, name)
            else: print("Invalid choice")

        case 6:
            print("* " * 3, "SORTING STUDENTS BY MARKS ", "* " * 3)
            group_list = list(groups.keys())
            for i, name in enumerate(group_list, 1):
                print(f"{i} - {name}")
            a = int(input("Select group: ")) - 1
            if 0 <= a < len(group_list):
                selected_group_name = group_list[a]
                path = groups[selected_group_name]
                sortedStudents = sortByMarks(path)
                printStudents(sortedStudents)
            else: print("Invalid choice")

        case 0:
            break
    input("Press Enter to continue...")
    clear_screen()