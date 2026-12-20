# ########################## File Handling Project ###################
from pathlib import Path

def readfilefolder():
    ff = Path("")
    items = list(ff.rglob('*'))
    for keys, values in enumerate(items):
        print(f"{keys} : {values}")
        
def createfile():
    while True:
        try:
            readfilefolder()
            base = Path("/home/muntaha/DevOps/Python-Programming-Automation/Sheriyans-Youtube-Python")
            file1 = input("Please Enter a file name you want to create: - ")
            path1 = base / file1
            if not path1.exists():
                with open(path1, 'w') as fs1:
                    data1 = input("What you want to write in the file: -")
                    fs1.write(data1)
                print("FILE IS CREATED SUCCESSFULLY")
                break
                
            else:
                print(f"File Named {path1} is already exists")
                break
        
        except Exception as error:
            print(f"This error is encountered: - {error}, Please try again")


def readfile():
    while True:
        try:
            readfilefolder()
            base = Path("/home/muntaha/DevOps/Python-Programming-Automation/Sheriyans-Youtube-Python")
            name1 = input("which file you want to read")
            path2 = base / name1
            
            if path2.exists() and path2.is_file(): 
                with open(path2, 'r') as fs2:
                    data2 = fs2.read()
                    print(data2)
                print("Successfully Data is read")
                break
            
            else:
                print("File doesn't exists")
                break
        
        except Exception as error1:
            print(f"We have encountered error while performing this operation {error1}")
        
        
def updatefile():
    while True:
        try:
            readfilefolder()
            base = Path("/home/muntaha/DevOps/Python-Programming-Automation/Sheriyans-Youtube-Python")
            name3 = input("which file you want to update\n")
            path3 = base / name3

            if path3.exists() and path3.is_file():
                with open(path3, 'a') as fs3:
                    data3 = input("Please enter a data you want in the file")
                    fs3.write("\n" + data3)
                with open(path3, 'r') as fs4:
                    data4 = fs4.read()
                    print(data4)
                    print("The given data is appended successfully")
                    break
            else:
                print("The File doesn't exsists")
                break
        
        except Exception as error3:
            print(f"The error is encountered: - {error3}")
            
def deletionfile():
    while True:
        try:
            readfilefolder()
            base4 = Path("/home/muntaha/DevOps/Python-Programming-Automation/Sheriyans-Youtube-Python")
            name4 = input("which file you want to deleted\n")
            path4 = base4 / name4
            
            if path4.exists() and path4.is_file():
                path4.unlink()
                print("The File is successfully Deleted")
                break
            else:
                print("Unable to locate a file")
                break
        
        except Exception as error4:
            print(f"The program is malfunctioned: - {error4}")
            
            
print("Press 1 for Creating a New File")
print("Press 2 for Creating a Read a File")
print("Press 3 for Creating a Update the File")
print("Press 4 for Creating a Deletion of the File")


check = int(input("Please Select one of the following: - "))

if check == 1:
    createfile()
    
if check == 2:
    readfile()
    
if check == 3:
    updatefile()
    
if check == 4:
    deletionfile()