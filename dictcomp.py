# a = {"id":1,"mark":40,"percentage":53}
# keys =[]
# # loop odd ,store odd,remove 
# for key,value in a.items():
#     if value%2 != 0:
#         keys.append(key)
# for key in keys:
#     del a[key]
# print(a)


# a = {"id":1,"mark":40,"percentage":53}

# b = {k:v for k,v in a.items() if v%2==0}

# print(b)


# a = [1,5,-3,0,-4]

# b = {i:"positive" if i>0 else "negative" if i<0 else "zero" for i in a }

# print(b)


# even aanel square odd cube

# a = {"a":2,"b":5,"c":7}

# b = {i:v**2 if v%2 == 0 else v**3 for i,v in a.items()}

# print(b)



# Create a dictionary mapping numbers 1–20 to their cubes.

# a = {i: i**3 for i in range(1, 21)}

# print(a)



#From a string, build a dictionary of vowels and their counts.

# a = "hello world"

# vowels = "aeiou"

# b = {i: a.count(i) for i in vowels if i in a}

# print(b)


#Create a dictionary mapping a word to its reversed form.



#Convert list of tuples to dict but skip tuples with None.

# a = [(1, "Alice"), (2, None), (3, "Charlie"), (4, None)]

# b = {i: j for i, j in a if i is not None and j is not None}

# print(b)

#Build a dictionary of items and prices with discount applied.

# prices = {
#     "pen": 20,
#     "book": 100,
#     "bag": 500,
#     "pencil": 10
# }

# discount = 10

# result = {i: j - (j * discount / 100) for i, j in prices.items()}

# print(result)


#Filter dictionary to keep keys that start with a vowel.

# a = {
#     "apple": 100,
#     "banana": 50,
#     "orange": 80,
#     "grapes": 60,
#     "umbrella": 200
# }

# b = {i: j for i, j in a.items() if i[0].lower() in "aeiou"}

# print(b)


#Build a dictionary of index: value for a given list.

# a = ["apple", "banana", "orange", "mango"]

# b = {i: j for i, j in enumerate(a)}

# print(b)


#Reverse a dictionary but only keep unique values.

# a = {
#     "a": 10,
#     "b": 20,
#     "c": 10,
#     "d": 30,
#     "e": 20
# }

# b = {j: i for i, j in a.items() if list(a.values()).count(j) == 1}

# print(b)



#Create a dictionary of prime numbers and True/False.

# a = {i: all(i % j != 0 for j in range(2, i)) for i in range(1, 11)}

# print(a)


# Convert a list into a dictionary with counts using comprehension.

# a = [1, 2, 2, 3, 3, 3, 4, 4]

# b = {i: a.count(i) for i in set(a)}

# print(b)



#Build a dict of numbers 1–30 and mark them 'odd' or 'even'.

# a = {i: "even" if i % 2 == 0 else "odd" for i in range(1, 31)}

# print(a)


#Create a dictionary mapping student names to pass/fail by marks.

# marks = {
#     "Alice": 85,
#     "Bob": 35,
#     "Charlie": 75,
#     "David": 28,
#     "Emma": 60
# }

# result = {i: "Pass" if j >= 40 else "Fail" for i, j in marks.items()}

# print(result)



a = {"a":1,"b":"yusra","c":21,"d":"Futura labs"}

b = {i:j for i,j in a.items() if isinstance(j,str)}

print(b)