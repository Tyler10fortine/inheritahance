class dad :

    def __init__(self, eyes, aggressive):
        self.eyes = eyes
        self.aggressive = aggressive
    
    def display(self):
        print("Your eye color is", self.eyes) 
        print("how aggressive you are:", self.aggressive)  

class son(dad):

    def __init__(self , eyes, name , age , aggressive):

        self.name = name
        self.age = age
        dad.__init__(self, eyes, aggressive)


obj = son("blue", "john", 11, True)

obj.display()