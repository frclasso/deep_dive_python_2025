# list comprehension
numlist = [1,2,3,4,5]
res = [x * 2 for x in numlist]
print(res)
print()

# Map function
res2 = map(lambda x :  x * 2, numlist)
print(list(res2))
print()