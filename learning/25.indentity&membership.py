y=x = [1,2,3]
z= [1,2,3]
print(x==y)
print(x==z)
print("****")
print(x is y)
print(x is z)

a = [2,4,6]
b=[3,6]

print(a==b)
print(a is b)


del a[0]
a[0]= 3
print(a==b)
print(a  is not b)


animal = ["dog", "cat"]
print("dog" in animal)

animal = "wolf"
print("w" in animal)
print("a" not in animal)