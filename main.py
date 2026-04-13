from system.student import Student
from system.fileHandler import saveInfo , viewInfo ,saveSub, viewSub, saveBill , viewBill
from system.subject import Subject
from system.bill import Bill

def menu():
    print("======== Student Management System ========")
    print("1. Add Student")
    print("2. View Student")
    print("3. Add Subjects")
    print("4. View Subjects")
    print("5. Add Student Bill")
    print("6. View Student Billing")
    print("7. Exit")


def main():

    while True:

        menu()

        choice = input("Enter the Choice : ")    

        if choice == "1":
            name = input("Enter Student Name : ")
            stClass = int(input("Enter the Class : "))
            rollNo = int(input("Enter the Roll No : "))
            sec = input("Enter the section : ")

            s = Student(name,stClass,rollNo,sec)
            saveInfo(s)
            print("Successfully Added ! ")


        elif choice == "2":
            view = viewInfo()
            for v in view : 
                print(f"Name : {v[0]} , Class : {v[1]} , Roll NO : {v[2]} , Section : {v[3]}")
        
        elif choice == "3":
            sub = input("Enter the Subject : ")
            sj = Subject(sub)
            saveSub(sj)
            
        
        elif choice == "4":
            subjectList = viewSub()

            if len(subjectList) == 0 :
                print("No Subject Found")

            else :
                print("Subject List : ")    
                for v in subjectList:
                    print(v)
            
                
        elif choice == "5":
            name = input("Enter the Student Name : \n")
            stClass = input("Enter the Class : \n")
            sec = input("Enter the Class Section : \n")
            rollNo = int(input("Enter the Roll No : \n"))
            amount = int(input("Enter the Bill Amount : \n"))

            b = Bill(name,stClass,sec,rollNo,amount)
            saveBill(b)

            print("Bill Save Successfully")

        
        elif choice == "6":
            billsss = viewBill()

            if not billsss : 
                print("Not Found")

            else :     

                for b in billsss :
                    print(f"Name : {b[0]} , Class : {b[1]} , Roll NO : {b[3]} , Section : {b[2]} , Amount : {b[4]}")
        
        
        elif choice == "7":
            print("Existing System....")
            break
        
        else :
            print("Invalid Choice ")
        

if __name__ == "__main__" :
    main()
        