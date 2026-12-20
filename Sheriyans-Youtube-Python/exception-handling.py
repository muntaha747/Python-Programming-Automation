# a = input("Tell your number: - ")
# try:
#     print(10/a)
    
# except Exception as err:
#     print("Sorry there is an error")
    
# else:
#     print("Good there is a no exception")
    
# finally:
#     print("I will run no matter what")


# # except ZeroDivisionError:
# #     print("Sorry you cannot divide by 0")
# # except ValueError:
# #     print("Please Enter a number")
# # Execptional error key words
# # try, except, else, finally, raise

# age = int(input("tell your age: - "))

# try:
     
#     if age < 10 or age > 18: 
#         raise ValueError("Your age must be between 10 and 18")
#     else:
#         print("Welcome to the club")
# except Exception as err:
#     print(f"an error occured as {err}")
    
    
# print("The Club will start Soon")



# Question for the Error Handling.


while True:
    
    try:
        age = int(input("Enter your age"))
        if age >= 10 and age <= 18:
            print("Your age is correct. Welcome to the club!")
            break
        else:
            raise ValueError("Age must be between 10 to 18 year")
            
    except Exception as err:
        print(f"Error: {err}. Please Enter a Correct Age")
        
    finally:
        print(f"Age Check is Finished")
        
