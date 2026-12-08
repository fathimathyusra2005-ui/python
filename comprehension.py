# a = 10
# b = 3
# print(a%b)
# print(a//b)
# print(a**b)

# c=a

# print(a is b)

# print(a is not b)

# print(id(a))

# print(id(b))

# print(id(c))

# c = [1,2,3,4,5]

# if a in c:
#     print("present")
# else:
#     print("not present")

# if a>b:
#     print(a," is greater")
# else:
#     print(b,"is greater")



# age = 21
# if age>18:
#     print("eligible for voting")
# else:
#     print("not eligible for voting")


# score = 85
# if score >= 90:
#     print("Grade: A")
# elif score >= 80:
#     print("Grade: B")
# elif score >= 70:
#     print("Grade: C")
# else:
#     print("Grade: F")


# username = "admin"
# password = "pass123"
# if username == "admin":
#     print("ok")
#     if password =="pass123":
#         print("success")
#     else:
#         print("incorrect")
# else:
#     print("not found")



# a = [1,2,3,4]
# for i in a:
#     print(i)

# for i in range(10):
#     print(i)


# 


# for i in range(1,5):
#     for j in range((2*i)-1):
#         print("*",end = "")
#     print()

# count = 0
# print(count)
# while count<3:
#     print(count)
#     count +=1


# a = [1,2,3,4,5]
# print(len(a))
# i = 0
# sum = 0
# while i < len(a):
#     sum += a[i]
#     i+=1
# print(sum)


# for i in range(1,6):
#     if i == 2:
#          continue
#     if i == 4:
#          break
#     print(i)


# n = [1,2,3,4,5]
# square = []
# for i in n:
#      square.append(i**2)
# print(square)


# a = [2,5,-4,-1,8,-34]
# positive = []
# for i in a:
#      if i>0:
#           positive.append(i)
# print(positive)

# a = [i**2 for i in range(1,5)]
# print(a)


# b = [2,5,-4,-1,8,-34]
# c = [i for i in b if i > 0]
# print(c)


# d = [2,4,5,6,3]
# k = 2 
# e = [d[i:i+k] for i in range(0,len(d),k)]
# print(e)


# g = [3,4,2,1,5]
# f = [i for i in g if i%2!=0]
# print(f)

# h = [[1,2],[4,5,6],[7,8,9,10]]
# j = [j for i in h for j in i]
# print(j)

#Generate squares of numbers 1 to 100 using list comprehension.

# a = [i**2 for i in range(1,100)]
# print(a)

#Extract all uppercase letters from a string.

# text = "Hello WORLD Python"

# uppercase = [i for i in text if i.isupper()]

# print(uppercase)

#convert nested sublist

# n = [[1, 2], [3, 4]]

# result = [j for i in n for j in i]

# print(result)


#Create a new list replacing every even number with its square.

# n = [i**2 if i%2==0 else i for i in range(1,10) ] 

# print(n)

#Generate a list of cubes for numbers divisible by 3.

# n =[i**3 for i in range(1,10) if i%3 == 0]

# print(n)


#Extract words starting with a vowel from a sentence.

# n = "python is a programming language"

# x = "aeiou"

# vowel =[i for i in n.split() if i[0] in x]

# print(vowel)


#Create a list of reversed strings.

# x = "python is a programming language"

# y = [i[::-1] for i in x.split()]

# print(y)

# Extract only integers from a mixed list.

# a =[5,3.2,56,2.67]

# b = [i for i in a if isinstance(i,int)]

# print(b)


# Generate Cartesian product for two lists.

# a = [1,2,3]

# b=['a','b','c']

# c=[(i,j) for i in a for j in b]

# print(c)


#From a matrix, extract the diagonal into a new list.

# a = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]

# b = [a[i][i] for i in range(len(a))]

# print(b)


#Generate all two digit combinations from digits 1–5.


# a = [1, 2, 3, 4, 5]

# b = [(i, j) for i in a for j in a]

# print(b)


#Create a list of dictionaries from two lists (id and name).






#Convert a list of temperatures to 'Hot' or 'Cold'.

# temperatures = [15, 25, 35, 40, 10, 30]

# result = ["Hot" if i >= 30 else "Cold" for i in temperatures]

# print(result)



#Convert list of numbers into strings but keep integers only.

# a = [10, 20.5, 30, 40.8, 50]

# b = [str(i) for i in a if isinstance(i, int)]

# print(b)