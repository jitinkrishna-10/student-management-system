students = {}


def s_m_s():
    global students
    while True:

        print('__Student Managment System__')
        print('1. Add student')
        print("2. View Student's marks")
        print('3. Search Student')
        print('4. Update Marks')
        print('5. Delete Student')
        print('6. Show Topper')
        print('7. Class Average')
        print('8. Exit')
        choice = int(input('Enter Choice:'))
        if choice == 1:
            name = input('Enter name: ')
            marks = int(input('Enter marks:'))
            students.update({name: marks})
            print(f"updated student's list:{students}")

        elif choice == 2:
            find = input('enter students name:')
            result = students.get(find)
            if result is not None:
                print(f"{find}'s marks: {result}")
            else:
                print("Student not found.")
        elif choice == 3:
            search = input('enter students name:')
            result = students.get(search)
            if result is not None:
                print(f"{search} found with marks: {result}")
            else:
                print("Student not found.")
        elif choice == 4:
            change = input(
                'Enter the name of the student that you want to change the marks of:')
            updated_marks = int(input('Enter the updated marks:'))
            students[change] = updated_marks
            print(f"updated marks of {change} are {updated_marks}")
            print(students)
        elif choice == 5:
            delete = input('Enter the name of the student to delete: ')
            students.pop(delete)
            print("student's information deleted")
            print(students)
        elif choice == 6:
            topper = max(students, key=students.get)
            highest_marks = students[topper]
            print(f"The topper is {topper} with highest marks {highest_marks}")
        elif choice == 7:
            all_marks = students.values()
            average = sum(all_marks)/len(students)
            print(f"Class average is:- {average:.2f}")
        elif choice == 8:
            print('Closing the program')
            break
        else:
            print('INVALID INPUT')


s_m_s()
