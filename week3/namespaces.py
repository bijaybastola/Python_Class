# import math 

# pi = 3
# print(pi)

# def myFunc():
#     pi = 4
#     print("my local func is : ", pi)
# myFunc()

# print(pi)
# print(math.pi)

# x=10

# def blah():
#     global x
#     print("In blah, x =", x)
#     x=20

# print("Initially, x= ", x)    
# blah()
# print("post blah, x= ", x)   

# max(1, 2,3 ,4 ,5, -4)

# def our_max(first, *rest):
#     biggest = first
#     for value in rest:
#         if value > biggest:
#             biggest = value
#     return biggest
# our_max(2,34,34,5,5,6,3)

def foo(x = 42):
    print(x)

def foo2(x, y = 10, *z):
    print(x, y, z)    


foo(15)
foo()
foo(x=10)
foo2(20, 15)
foo2(10, 20, 30, 40, 50)