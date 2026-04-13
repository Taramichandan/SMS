class Subject :

    subjects = set()

    def __init__(self,sub):
        self.sub = sub
        Subject.subjects.add(sub)

    def display(self):
        print(f"{self.sub}")
        

        


