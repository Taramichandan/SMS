from system.student import Student
from system.subject import Subject
from system.bill import Bill

def saveInfo(student):
    with open("student.txt" , "a") as file:
        file.write(f"{student.name},{student.stClass},{student.rollNo},{student.sec}")


def viewInfo():
    students = []

    try :
        with open("student.txt" , "r") as file:
            for line in file :
                name,stClass,rollNo,sec = line.strip().split(",")
                #students.append((name.strip(),stClass.strip(),rollNo.strip(),sec.strip()))
                students.append((name,stClass,rollNo,sec))

    except FileNotFoundError : 
        print("No record found ")

    return students


def saveSub(subject):
    with open("subject.txt","a") as file:
        file.write(f"{subject.sub}\n")

def viewSub():
    subjects = set()

    try : 
        with open("subject.txt" , "r") as file:
            for line in file :
                sub = line.strip()  
                subjects.add(sub)  

    except FileNotFoundError : 
        print("No Subject exist")          

    return subjects        


def saveBill(bill):
    with open("bill.txt","a") as file:
        file.write(f"{bill.name},{bill.stClass},{bill.sec},{bill.rollNo},{bill.amount}\n")


def viewBill():
    stBills = []

    try :
        with open("bill.txt","r") as file :
            for line in file :

                parts = line.strip().split(",")

                if len(parts) != 5 :
                    print("Skipping Invalid lines : " , line.strip())
                    continue

                name,stClass,sec,rollNo,amount = parts
                stBills.append((name,stClass,sec,int(rollNo),int(amount)))

    except FileNotFoundError :
        print("Not Found")  

    return stBills              