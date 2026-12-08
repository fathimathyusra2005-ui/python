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


b = [6,4,3,2,7]
output = list(filter(lambda x:x%2==0,b))
print(output)