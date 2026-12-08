print("Welcome to the Student Data Organizer!")
print()
student_list = []
while True:
    print("Select an option: ")
    print("1.Add Student")
    print("2.Display All students")
    print("3.Update Students Information")
    print("4.Delete Student")
    print("5.Display Subjects Offered")
    print("6.Exit")
    print()
    choice=int(input("Enter your choice: "))
    print()
    if choice==1:
        print("Enter student details: ")
        Student_ID=int(input("Enter your student ID: "))
        Name=input("Enter your name: ")
        age=int(input("Enter your age: "))
        grade=input("Enter your grade: ")
        Date_of_Birth=input("Enter your birth date: ")
        Subject_list=input("Enter your subject: ").split(",")

        subject = set()

        for sub in Subject_list:
            subject.add(sub.strip())
        print()

        info = (Student_ID,Date_of_Birth)

        student={
            "name": Name,
            "age": age,
            "grade": grade,
            "subject": subject,
            "info": info
        }
        student_list.append (student)

        print()
        print("Student added successfully!")

    elif choice==2:
        print("Display All Student")

        for student in student_list:
            print(
                f"Student ID: {student['info'][0]} | "
                f"Name: {student['name']} | "
                f"age: {student['age']} | "
                f"grade: {student['grade']} | "
                f"subject: {student['subject']}"
            )     


    elif choice==3:
        print("Update Student Information")    

        Student_ID=int(input("enter student id: "))

        for student in student_list:
            print("")

            if student["info"][0]==Student_ID:
                print("Enter new details: ")

                student["name"] = input("Name: ")
                student["age"] = int(input("Age: "))
                student["frade"] = input("Grade: ")

                sudject_input = input("Subjects (comma seperated): ").split(",")
                subject_set = set()
                for sub in subject_set:
                    subject_set.add(sub.strip())
                    student["subject"] = subject_set

                    print()
                    print("Student information updated successfully!")
                    
            else:
                print("student not found")

    elif choice==4:
        print("Delete Student")
        std_id = int(input("Enter your student id: "))
        for std in student_list:
            if std["info"][0]==std_id:
                student_list.remove(std)
                print("Student deleted successfully!")
                
            else:
                print("Id not match")

    elif choice == 5: 
        
        all_subject = set() 
    
        for student in student_list:  
            
            if "subjects" in student:  
                
                subjects = student["subjects"]
                
                for sub in subjects:  
                    all_subject.add(sub)
        
        print("Subjects Offered") 
        
        if all_subject:
            for subject in sorted(all_subject):
                print(subject)
        else:
            print("No Subjects Found!")
    

    elif choice==6:
        print("Exit the programe. Thank you")
        break
    else:
        print("Invalid choice. Please try again.")
        