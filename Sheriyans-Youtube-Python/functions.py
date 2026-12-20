# print() # This is inbuilt function 
# () # this is how you call the function.
# # print("hello how are you")
# #def # this is user defined function
# def hello():
#     print("This is a hello function so i am doing hello")
# hello()

# # These are called positional parameters and arguements
# def sum(a,b): # These a,b are called postional arguements.
#     print(f"The sum of the paramters is {a+b}")
# sum(12,12)
# sum(45,45)


# # Key word Parameters and Arguements
# def hello(name, age): # These name, age is the key word arguement
#     print(f"your name is {name} and your age is {age}") 
# hello(name = "Muntaha", age = 33)  

# # Default parameters and arguements.
# def sum(a,b=45): # These a,b are called postional arguements.
#     print(f"The sum of the paramters is {a+b}")
# sum(45,45)

# # Question? I will be passing a string to check is it a pallindrome or not?
# def pallindrome(str):
#     rev = ""
#     for i in range (len(str)-1,-1,-1):
#         rev = rev + str[i]
#     if rev == str:
#         print("The string {str} which you proivided is pallindrome")
#     else:
#         print("The string {str} you provided is not a pallindrome")
            
# pallindrome(input("Please enter your string to check weather it is pallindrome or not\n"))




# Functions Questions?
# print("Hello how are you") Print is also the function

# def is the user defined function and it is used to create a function.

# def hello():
#     print("this is a hello function which is the user defined function and i am performing hello")
# hello()

# def sum(a,b):  # --> a and b are the parameters which are written in the function.
#     print(f" The sum of your number is {a + b}")
# sum(12,12) # --> 12 and 12 are the arguements which we provide inside the function.
# a = 12
# b = 12
# print( a + b )
# c = 45
# d = 45
# sum(45,45)
# sum(90,0)


# Keyword Arguements

# def hello(name, age):
#     print(f"your name is {name} and your age is {age}")
    
# hello(name = "Muntaha", age = 33) # --> This is called Keyword Arguement

# Default Parameter and the arguement
# def hello(a, b = 45):  # --> this is default parameter
#     print(f"The sum of a + b is {a + b}")

# hello(45) # --> This is the default arguement


# Question check if the string is pallindrome or not?

# def pallindrome(str):
#     rev = ""
#     for i in range(len(str)-1, -1, -1):
#         rev += str[i]
#     if str == rev:
#         print("Hey your string is pallindrome")
#     else:
#         print("Hey your string is not a pallindrome")
#     print(rev)
    
# pallindrome("naman")
# pallindrome("cursor")



# What is the difference between print and return?

# def hello ():
#     # print("hello how are you doing")
#     return "hello how are you doing"
    
# hello()
# print(hello())
# a = hello()
# print(a)


