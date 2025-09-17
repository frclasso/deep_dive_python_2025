keys = ['a', 'b', 'c', 'e', 'd']
values = [1, 2, 3, 4, 5]
myDict = {k:v for (k, v) in zip(keys, values)}
print(myDict)
print()

#fromkeys
mydict2 = dict.fromkeys(range(10), 'number')
print(mydict2)
print()

mydict3 = {x: x** 2 for x in range(5)}
print(mydict3)
print()
# if condition
mydict4 = {x: x**3 for x in range(10) if  x **3  % 4 == 0}
print(mydict4)
print()

# dict comprehension with nested loops
mydict5 = {x : {y : x + y for y in range(3)} for x in range(3)}
        
print(mydict5)
print()