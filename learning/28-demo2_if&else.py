 
number = float(input("enter the a nuber:"))
if number>0 and number<100:
    print("The numbered  entered is between 0-100... ")
else:
    print("The numbered entered is not between 0-100...")    


number = int(input("enter the your number:"))
if (number%2==0) :
    if  number>0:
       print("There entered number is a positive even number... ")
    else:
        print("the entered number is even number but number is negative...")   
else:
    print("The entered number is not even number...") 


user_name = "nurlangasimzade"
password = "12345"

user = input("Enter the your username:")
kod = input("Enter the your password:")

if user == user_name:
    if password==kod:
       print("Username and password is true you have successfully logged in ...")
    else:
       print("Your username is correct but password is not you were not able to log in successfully...")  
else:
    print("Your username and password is wrong , you were not able to log in succcessfully... ")    
    
x =int(input("1.enter the number:"))
y =int(input("2.enter the number:"))
z =int(input("3.enter the number:"))

if x>y and x>z:
    print("x is bigger number")
elif (y>x) and y>z:
    print("y is bigger number")
elif z>x and z>y:
    print("z is bigger number")   
else:
    print("Your entered is inccorect number...")     

vize1 =float(input("1.vize points:"))
vize2=float(input("2.vize points:"))
final=float(input("final points:"))
average = (((vize1 + vize2)/2)*0.6) +(final*0.4)
#interrupted_passed = (average>=50 )or (final>=70)

if (average>=50 )  :
    if (final>=50):
        print(f"average points: {average} and  pass to class successfully... ")
    else:
        print(f"average points{average} but you must get at least  50 point in the final")    
else:    
    print(f"average points: {average} your average is not enough ")
   

name = input("enter the your name:")
weight = float(input("enter the your weight:"))
height = float(input("enter the your height:"))

index = ((weight) / (height **2))

if (0<index) and (index<=18):
    print(f"body mass index:{index} and your weight assessment is weak ")
elif (19<index) and (index<=25):
    print(f"body mass index:{index} and your weight assessment is normal")
elif (26<index) and (index<=30):
    print(f"body mass index:{index} and your weight assessment is weightly")
elif (31<index) and (index<=35):
    print(f"body mass index:{index} and your weight assessment is obez")
else:
    print("your weight information is incorrect.")    