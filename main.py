from pyscript import display, document

class Classmates: #creation of class
    def __init__(self, name, section, favsub):
        self.name = name
        self.section = section
        self.favsub = favsub
    

def introduce(self):
        return f'Hi, I am {self.name}, My favorite subject is {self.favsub}, My section is {self.section}'
classmate=  [Classmates("Miguel", "Ruby", "SS"),
        Classmates("Francis", "Ruby", "English"),
        Classmates("Jamie", "Ruby", "PE"),
        Classmates("Gab", "Ruby", "Math"),
        Classmates("Vaughn", "Ruby", "English")]
    
def add(e):
        name = document.getElementById("name").value
        favsub = document.getElementById("favsub").value
        sec = document.getElementById("section").value
        newstudent = Classmates(name, favsub, sec)
        classmate.append(newstudent)
        display(f'{name} has been added!')

def show(e):
        document.getElementById("out").innerHTML = ""
        for student in classmate:
            introduction = student.introduce()
            display(introduction, target="out")    



