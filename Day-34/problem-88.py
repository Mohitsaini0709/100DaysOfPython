# Ek function banao:
# 1. Function ka naam find_maximum rakho.
# 2. *args use karo.
# 3. for loop se sabhi numbers check karo.
# 4. Sabse bada number return karo.
# 5. Function ko 10, 50, 30, 90, 20 ke saath call karo.

def find_maximum(*args):
    maximum = args[0]
    for i in args:
        if i > maximum:
            maximum = i


    return  maximum
    
result = find_maximum(10,203,45,67,89,543)    

print(result)

