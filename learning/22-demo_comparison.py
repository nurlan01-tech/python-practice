#number1 = float(input("enter the first number:"))
#number2 = float(input("enter the seccond number:"))

#result = (number1>number2)
#print(f"a: {number1} is greated than b: {number2} ; {result}")

#viza1 = int(input("1. viza result:"))
#viza2 = int(input("2. viza result:"))
#final = int(input(" final result:"))

#average = (((viza1 + viza2)/2)*0.6) + (final* 0.4)
#result = (50<=average)
#print(f"average result:{average} and class plassing status {result}")

#number = float(input("enter the number:"))
#result = ((number% 2)==0)

#print(f"the candition taht the entered nuber is odd: {result}")

#number = float(input("enter the one number:"))
#result= (number>0)
#print(f"the candition that the entered nuber is positive: {result}")
email = "nurlan"
password= "1234"

enetered_email = input("enter the e poct:")
enetered_password = input("enter the password:")

kontrol_email = (enetered_email.lower().strip()==email)
kontrol_passwrod = (enetered_password.lower().strip()==password)
print(f"the candition that the email is true: {kontrol_email} and the candition that the password is true:{kontrol_passwrod}") 