# students = [
#      ("Sneha", 85),
#      ("Rahul", 70),
#      ("Amit", 90)
# ]

# sorted_list = sorted(students, key = lambda x:x[0])

# print(sorted_list)


# d1={'banana': 1, 'cherry': 2, 'apple': 3}

# d2 = dict(sorted(d1.items(), key = lambda x:x[0]))

# print(d2)


# 2nd largest 

def sec_largest(a):
    first = a[0]
    sec = a[0]
    for i in a:
        if i > first:
            sec = first
            first = i
        elif i > sec and i != first:
            sec = i
            
    return sec
print(sec_largest([5,3,10,22]))