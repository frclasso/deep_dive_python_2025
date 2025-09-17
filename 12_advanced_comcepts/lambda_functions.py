# syntax 
# llambda arguments: expression
calc = lambda num: 'even number' if num % 2== 0 else 'odd number'
print(calc(10))
print(calc(7))
print()

myname = 'Fabio'
print(lambda name: name)
print((lambda string:string.upper())(myname))
print()

def calc_cube(num):
    return num ** 3

lambda_cube = lambda num : num ** 3
print(calc_cube(3))
print(lambda_cube(3))
print()

numlist = [1,2,3,4,5,6,7,8,9,10]
odd_nums = list(filter(lambda n: n % 2 != 0, numlist))
print(odd_nums)
print()

filters = lambda s: ''.join([ch for ch in s if not ch.isdigit()])
print("Filter_nums():", filters('F1ab2i3oC123l4a5s6s0o'))
print()

find_sum = lambda n: sum(int(x) for x in str(n))
print('find_sum():', find_sum(12345))
print()

striung_nums = ['1', '2', '3', '4', '5', '-1', '-2', '-3']
print('Sorted numerically:', sorted(striung_nums, key=lambda x: int(x)))
print('Sorted by absolute value:', sorted(striung_nums, key=lambda x: abs(int(x))))
print('Operation onmm each item using map:, list(map(lambda x str(int(x) + 10, striung_nums)))', list(map(lambda x: str(int(x) + 10), striung_nums)))