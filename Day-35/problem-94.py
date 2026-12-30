# Ek Student class banao using __init__().

# Requirements:
# - name
# - roll_no
# - course
# Do objects banao:
# - Student 1: Rahul, 101, Python
# - Student 2: Amit, 102, Java

class Student():
    def __init__(self , name , roll_no , course):
        self.name = name
        self.roll_no = roll_no 
        self.course = course

s1 = Student("Mohit", 31 , "AI") 
print(s1.name , s1.roll_no , s1.course)       
