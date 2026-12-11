# def add(a,b):
#     return a + b
# print(add(10,20))


# def float_del(data):   
#     l ={k:v for k,v in data.items() if isinstance(v,float)}
#     for k in l:
#         del data[k]
#     return data
# dic = {"a":5,"b":8.5,"c":22.3}
# print(float_del(dic))

#ARGUMENTS

# def calc(a,b,c=4):
#     return a+b-c
# print(calc(50,b=20,c=10))


# def add_numbers(*args):
#     print(args)
#     print(sum(args))
# add_numbers(10,20,30)
# add_numbers(5,10,15,20,25)


#LAMBDA

# x = 2
# y = 3
# a = lambda x,y:0.5*x*y
# a = a(x,y)
# print(a)


# a = [1,3,5,4,7]
# output = list(map(lambda x:x**3,a))
# print(output)


# b = [6,4,3,2,7]
# output = list(filter(lambda x:x%2==0,b))
# print(output)

#Create a lambda that returns the absolute difference between two numbers.

# difference = lambda a, b: abs(a - b)

# print(difference(10, 5))  

# print(difference(5, 13))

#Use lambda inside map() to convert a list of integers into strings.

# numbers = [1, 2, 3, 4, 5]

# result = list(map(lambda x: str(x), numbers))

# print(result)



# Write a lambda to calculate the area of a triangle (0.5 * b * h).

# area = lambda b, h: 0.5 * b * h

# print(area(10, 5))



# Filter numbers that end with digit 5 using lambda.

# numbers = [15, 22, 35, 40, 55, 68, 75]

# result = list(filter(lambda x: x % 10 == 5, numbers))

# print(result)



# Sort a list of tuples by the second element using lambda.

# numbers = [(1, 30), (2, 10), (3, 20), (4, 5)]

# result = sorted(numbers, key=lambda x: x[1])

# print(result)



# Create a lambda to check if a string contains the letter 'a'.

# check = lambda x: 'a' in x

# print(check("apple"))
# print(check("hello"))



# Create a lambda to multiply three numbers.

# multiply = lambda a, b, c: a * b * c

# print(multiply(2, 3, 4))



# Use lambda + filter() to extract palindromes from a list.


# words = ["madam", "hello", "level", "python", "radar"]

# result = list(filter(lambda x: x == x[::-1], words))

# print(result)



# Use lambda + map() to add 10 to each number in a list.

# numbers = [1, 2, 3, 4, 5]

# result = list(map(lambda x: x + 10, numbers))

# print(result)



# Sort a list of dictionaries by length of name key using lambda.

# students = [
#     {"name": "John"},
#     {"name": "Alexander"},
#     {"name": "Anu"},
#     {"name": "David"}
# ]

# result = sorted(students, key=lambda x: len(x["name"]))

# print(result)



# Create a lambda that returns True if a number is between 10 and 50.

# check = lambda x: 10 <= x <= 50

# print(check(25))
# print(check(60))



# Use lambda inside reduce() to multiply all elements in a list.

# from functools import reduce

# numbers = [1, 2, 3, 4, 5]

# result = reduce(lambda x, y: x * y, numbers)

# print(result)



# Capitalize each string in a list using lambda + map().

# words = ["apple", "banana", "orange", "mango"]

# result = list(map(lambda x: x.capitalize(), words))

# print(result)



# Filter prime numbers using lambda (functional style).

# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]

# is_prime = lambda n: n > 1 and all(n % i != 0 for i in range(2, n))

# result = list(filter(is_prime, numbers))

# print(result)



# Use lambda to format a list of prices with a currency symbol.

# prices = [100, 250, 500, 750, 1000]

# result = list(map(lambda x: "₹" + str(x), prices))

# print(result)


# s=[]

# s.append("xory")

# print(s)


# def fact(n):
#     if n<=1:
#         return n
#     else:
#         return n*fact(n-1)
# print(fact(6))   



# def fibonacci(n):
#     if n<=1:
#         return n
#     else:
#         return fibonacci(n-1)+fibonacci(n-2)
# for i in range(5):
#     print(fibonacci(i))


# def rev(n):
#     if len(n)<=1:
#         return n
#     else:
#         return rev(n[1:])+n[0]
# print(rev("yusra"))


def sec_largest(a,first=float('-inf'),sec=float('-inf')):
    if not a:
        return sec #base case
    if a[0] > first:
        sec = first
        first = a[0]
    elif a[0] > sec and a[0]!= first:
        sec = a[0]

    return sec_largest(a[1:],first,sec)
print(sec_largest([5,8,12,3]))