# 1. Constructor mein private variable __marks = 70 rakho.
# 2. update_marks(marks) method banao.
# 3. Marks sirf 0 se 100 ke beech update hone chahiye.
# 4. Galat marks hone par "Invalid Marks" print karo.
# 5. show_marks() method se current marks print karo.

class Student():
    def __init__(self):
        self.__mark = 99

    def update_mark(self , mark):
        if mark>0 and mark<=100:
            self.__mark = mark 
            print("Marks Updated Succesfully")
        else:
            print("Invalid Marks!")

    def showMarks(self) :
        print(self.__mark)    


s1 = Student()      
s1.update_mark(67)
s1.showMarks()

