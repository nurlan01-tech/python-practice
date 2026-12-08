#################### List Methods ##############
# len() = character count
# max() = largest element 
# min() = smallest element 
# append() = add element to the end 
# insert() = to add an element anywhere
# pop() = delete the last element 
# remove() = delete the desired index element
# sort() = sorting elements
# reverse() = print on the reverse
# count() = How much this element 
#clear() = delete element 
##############################################################################

numbers = [1,5,6,3,6,2,7]
letters = ["a","g","f","e","e"]
result = len(numbers)
result = len(letters)


result = max(numbers)
result =max(letters)

result= min(numbers)
result = min(letters)
numbers.append(88)
letters.append("N")

numbers.insert(1,86)
letters.insert(-1,"Nurlan")


letters.pop(-2) 
numbers.pop(1)

numbers.remove(7)

letters.sort()

letters.reverse()
numbers.reverse()

result =numbers.count(6)
result=letters.count("e")

numbers.clear()
letters.clear()

print(letters)