import sys


students = {}


def add_students():
    global students

    while True:
        name= input("\nEnter student name:").strip().title()
        if name in students:
            print("Student already exists!")
            add_students()
        if name:
            break
        print("Name cannot be empty, try again!")
    
    while True:
        try:
            age =int(input("Enter age:"))
            if age <=0:
                raise ValueError
            break
        except ValueError:
            print("Age not valid, enter a valid age")
            
    grade = input("Enter grade of student:").strip().upper()
    
    students[name] = {
        "age": age,
        "grade": grade,
        "courses": []
    }
    print(f"Student {name} added!")

def view_students():
    global students

    if not students:
        print("\nNo students found!")
        return
    
    print("\n-----Student List-----")
    for name, info in students.items():
        print(f"name: {name}")
        print(f"Age: {info['age']}")
        print(f"Grade: {info['grade']}")
        print(f"Courses: {','.join(info['courses']) 
                           if info['courses']
                           else 'None'}")
        print("-"*29)

    

def search_student():
    global students
    name = input("\nEnter studetn name to search:").strip().title()

    if name in students:
        info = students[name]
        print("\n---- Student Found -----")
        print(f"Student name: {name}")
        print(f"Student age: {info['age']}")
        print(f"Student grade: {info['grade']}")
        print(f"Student enrolled courses: {','.join(info['courses'])   if info['courses']  else 'None'}")
        print("-" * 30)
                                                       
                                                       
    else:
        print("\nStudent no found!")
    


def update_grade():
    global students
    name = input("\nEnter student name to update grade:").strip().title()
    if name in students:
        new_grade=input(f"Enter new grade for {name}").strip().upper()
        students[name]["grade"] = new_grade
        print(f"{name}'s grade has been updated to {new_grade}!")

    else:
        print("\nStudent not found!")

def enroll_course():
    global students

    name = input("\nEnter a student name to enroll the courses:").strip().title()
    
    
    if name in students:
        print("Enter courses one by one. Type '-1' when finished:")
        while True:
            course = input("Course: ").strip().title()
            if course.lower() == "-1":
                break
            if course:  # skip empty
                students[name]["courses"].append(course)
        print(f"{name} enrolled in: {', '.join(students[name]['courses'])}.")
    else:
        print("Student not found!")
    

def delete_student():
    global students

    name = input("\nEnter a student name to delete his/her data:")

    if name in students:
        
        confirm  = input(f"Are you sure to delete student {name} (y/n):").strip().lower()
        if confirm =="y" | "Y":
            del students[name]
            print(f"Student {name}'s  data has been deleted: ")
        else:
            print("Deletion Cancelled")
            

    else:
        print("\nStudent not found!")







def main():
    while True:
        print("\n----Student Course Management System----")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Students")
        print("4. Update Grade")
        print("5. Enroll in Course")
        print("6. Delete Student")
        print("7. Exit")


        choice=input("Enter choice 1-7:")
        
            

        match choice:
            case '1':
                add_students()
            case '2':
                view_students()
            case '3':
                search_student()

            case'4':
                update_grade()
            case'5':
                 enroll_course()

            case'6':
                delete_student()

            case'7':
                
                print("Exiting System....")
                exit()
            case _:
                print("Wrong choice, try again!\n")
                


main()
        
