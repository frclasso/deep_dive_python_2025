numlist = [1, 2, 3, 4, 5]
res = [val * 2 for val in numlist]
print(res)
print()

res2 = [val for val in numlist if val % 2 == 0]
print(res2)
print() 

# range lists
numlist2 = [i for i in range(10)]
res3 = [(x,y) for x in numlist for y in numlist2 if x != y]
print(res3)
print()

mat = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
res4= [val for row in mat for val in row]
print(res4)
print()

# else condition
result = ['even'if n % 2 == 0 else 'odd'for n in range(10)]
print(result)
print()

# Nested list comprehensions
result2 = ['devesible by 2' if n % 2== 0 else 'divisible by 3' if n % 3 == 0 else 'other'for n in range(10)]
print(result2)
print()