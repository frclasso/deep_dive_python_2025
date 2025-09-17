#filter
# sybtax filter(function, iterable)

def startsWith(letter):
    return letter.startswith('F')

names = ['Fabio', 'Classo', 'Alice', 'Bob', 'Frank', 'Charlie']
result = filter(startsWith, names)
print(list(result))
print()


def evenNum(num):
    return num % 2 == 0

numlist = [1,2,3,4,5,6,7,8,9,10]
result = filter(evenNum, numlist)
print(list(result))
print() 

result2 = filter(lambda n :n % 2 == 0, numlist)
print(list(result2))
print()

# filter vs map
a = [1,2,3,4]
result3 = filter(lambda n: n % 2 == 0, a)
result4 = map(lambda n : n % 2 == 0, a)
print(list(result3))
print(list(result4))
print()

fruits = ['apple', 'banana', 'cherry', 'kiwi', 'mango']
result5 = filter(lambda f: len(f) > 5, fruits)
print(list(result5))
print()

# removing None and false values
data = ['Fabio', '', None, 'Classo', 0, 25, [], {}, 'Alice']
result6 = filter(None, data)
print(list(result6))
print()