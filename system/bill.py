class Bill :
    def __init__(self,name,stClass,sec,rollNo,amount):
        self.name = name
        self.stClass = stClass
        self.sec = sec
        self.rollNo = rollNo
        self.amount = amount

    def display(self):
        print(f"{self.name} , {self.stClass},{self.sec},{self.rollNo},{self.amount}")