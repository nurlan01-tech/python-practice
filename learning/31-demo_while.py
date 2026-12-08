numbers = [4,6,8,5,4,7,4,9,6,7]
"""
x=0
while x<len(numbers):
    print(numbers[x])
    x+=1
"""
"""
beginning = int(input("enter the beginning value:"))
finish = int(input("enter the finish value:"))

x = beginning
while x<finish - 1:
  x+=1
  if x%2==1:
    print(x)
"""
"""
x = 100
while x>0:
    print(x)
    x-=1
    """
"""
liste = []

x =0
while x<5:
    number = int(input("enter the a number:"))
    liste.append(number)
    x+=1
liste.sort()    
print(liste)    

"""

countries =[]


country_number=int(input("How many countries do you want to register:"))

x = 0
while x<country_number:
    country_name = input("cuntry name :")
    country_code=input("country code:")
    countries.append({
        "Country name ": country_name,
        "country_code": country_code
    })
    x+=1
for i in countries:
    print(i)