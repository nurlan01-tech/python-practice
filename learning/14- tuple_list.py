
list = [1,2,3,4]
tuple = (1,2,3,4)
"""
print(type(list))
print(type(tuple))

print(len(tuple))
print(list[1])
print(tuple[2])
"""

list  = ["Nurlan", "Revan"]
tuple = ("Nargiz","Asena")

#list[0]="Senan"

print(tuple.count("Asena"))
print(tuple.index("Nargiz"))
names = ("Attila","Cengiz","Teymur") +tuple

print(names)