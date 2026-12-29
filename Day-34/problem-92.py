def decoder(func):
    def wrapper():
        print("Welcome")
        func()
        print("Thank You!")
    return wrapper

@decoder
def greet():
    print("Hello Mohit")

greet()    