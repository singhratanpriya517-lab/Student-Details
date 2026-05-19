student = {}

try:
    with open("Student details.txt", "r") as file:
        for line in file:
            name, marks = line.strip().split(":")
            student[name] = marks
except:
    pass           
while True:
    print ("-------------STUDENT DETAILS---------")
    print("1.Add student")
    print("2.View students")
    print("3.Check result")
    print("4.Exit")

    choice = input("Enter your choice:")

    #Add student
    if choice == "1":
        name = input("Enter student name:")
        marks = int(input("Enter marks of student:"))
        student[name] = marks

        with open("Student details.txt" , "a") as file:
            file.write(f"{name} : {marks}\n")
            
        print(f"{name} Successfully added!")


    #view student
    elif choice == "2":
        if not  student:
            print("No student found!")
        else:
            for name,marks in student .items():
                print(name, ":", marks)

    #check result
    elif choice == "3":
         name = input("Enter student name :")

         if name in student:
             marks = student[name] 

             if marks >= 40:
                 print("pass") 
             else:
                 print("Fail")
         else:
             print("student not found!")   

    #exit
    elif choice == "4":
        print("...THANKS!....") 
        break

    else :
        print("Invalid choice!")    




