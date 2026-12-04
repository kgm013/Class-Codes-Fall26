'''
f(x) = (2*x) + 1
This is a function of x (Can also say that this is a function named f)
    This function will take a numeric input
    That input number will be used as the value of x in this equation
        So that number will first be multiplied with 2, then we will add 1 to it

f(5) => 11

1) When we define a function, we are essentially creating a template
2) When we pass a value to the aforementioned function, a that value goes through template
        very important to know the datatype that a function accepts

IN CS, NOT ALL FUNCTIONS REQUIRE AN INPUT VALUE

Procedures (from pseudocode) are known a void functions in programming
    These functions do not return anything
'''

# A void function that needs no input
def Greetings():
    print("Welcome to CS @ Zainematics")

'RMMBR, WE ALWAYS NEED TO CALL A FUNCTION TO RUN IT'
# Greetings()

# A void function with a single input
def Greetings1(name):
    print(f"Welcome dear {name}")

# Greetings1("Zunaira")


# f(x) = (2*x) + 1
def eq(x):
    y = (2*x) + 1
    print(y)

# eq(5)

# TODO: RMMBR that a procedure (or a void function) does not need to print - it may or it may not
# TODO: A function can also print, the only thing you need to ensure is that it returns

# A function with no inputs
def giveNum():
    return 5

'Since the value 5 is being returned, we need to do smth with it - use it'
'We can either print it or store it in a variable'
'Good practice is to always store returned values in a variable b4 doing anything else with them'

num = giveNum()
# print(num)

def giveNum1():
    print("Ariel Ariel... HU HU")
    return 420

val = giveNum1()
# print(val)
newVal = val + 5
# print(newVal)


#Function with Inputs

def eq(x, y):
    return (8*x) + (9/y)


userX = int(input("Enter num 1: "))
userY = int(input("Enter num 2: "))

ans = eq(userX, userY)
print(ans)