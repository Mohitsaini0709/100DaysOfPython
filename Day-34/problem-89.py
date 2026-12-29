# Ek function banao count_greater(*args) jo:
# 1. Multiple numbers accept kare.
# 2. Loop se har number check kare.
# 3. Jo numbers 50 se greater hain, unki counting kare.
# 4. Finally count return kare.

def count_greater(*args):
    count = 0
    for i in args:
        if i > 50:
            count += 1
            print("number is " , i)
    return count      

result = count_greater(45,23,444,232,131,24,56,51,55,3,4,3,2,12)
print(result)