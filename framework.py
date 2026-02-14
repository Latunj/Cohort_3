


# print("Hello world")
# print(1+1)
# print(2-1)
# print(2*2)
# print(2**3)
# print(6/2)
# print(6//2)

# class_attendance=8
# while class_attendance ==8:
#     print("class should start")
#     break
# else: print("class should stop")


# christmas=12
# countdown=0
# while christmas!=countdown:
#     print("Not yet christmas")
#     break

# if christmas==countdown:
#    print("Yayyyyyyyyyyyyyy!It's christmas!!!!!!!")

# elif christmas==2:
#     print("viola!!!! It's boxing day")
# else:
#     print("Oops sorry.....")


# while True:
#     if christmas>0:
#         christmas=christmas=1
#         print(christmas)
#         if christmas==0:
#             print("Yaayyyyyyyyyyyyyyyyyyyyyy we go do obleeee- it's christmas")
        
#         #list
students_in_cohort3=["Mr Odo", "Mr Shina", "Mr Ayodeji", "Ms Oluwapelumi", "Mr Shadrack", "Mr Adeayo", "Ms Olaitan", "Mr Obalabi"]
fst=students_in_cohort3[0]
lst=students_in_cohort3[7]
# print(fst,lst)

#         #for loop

car_brand=["Toyota", "Datsun","Masda", "suv", "Ford", "Volvo", "Benz"]
# mdl=student3[4]
lst=students_in_cohort3[7]
# # print(mdl,lst)

#         #for loop

#         # Function that prints a message
def print_message():
    print("Hello from the print function!")

# Function that returns a value
def return_message():
    return "Hello from the return function!"

# # Function that calls the two previous functions
def call_functions():
    print_message()                 # call print function
    message = return_message()      # call return function
    print(message)                  # use returned value

def addition():
    first_number=34
    second_number=289
    sum=first_number+second_number
    print(sum)
#     #codeblock

def return_string():
    return "Testing"

def call_two_functions():
    addition()
    message=return_string()
    print(message)
    
def Addition(firstNumber, secondNumber):
    sum=firstNumber+secondNumber
    print(sum)



username="olaitan"
password="obalabi123"
def user_validation(check_username ,check_password):
    if check_username==username and check_password==password:
        print("Username and password is authenticated, login in...")
    else:
        print("Username or password not found")
# user_validation("Isral", "srwuiqban123")

# def Cat():
#     legs=4
#     eyes=2
#     whisk=20
#     body_size="small"
#     print("cat has",legs,"legs", "and", eyes,"eyes")
# Cat()

if __name__=="__main__":
    user_validation()
    addition()
    return_string()
    call_two_functions()

