

#FUCNTONS
# print(round(34.4))

# def print_highest_mark(marks):
#     print(max(marks))

# def highest_mark(marks):
#     return max(marks)

# marks = [78, 92, 85]

# print_highest_mark(marks)
# top = highest_mark(marks)
# print(top + 5)

#METHODS

# s = "hello world"
# print(s.capitalize())
# print(s.find("world",0, 13))
# print(s.lower())
# print(s.upper())
# print(s.startswith("world", 6))
# print(s.split(' '))
# s = "Hello {name}, you are {age} years old."
# print(s.format(name = "Alice", age = 30))

#Pratice 
#Greet the User by Name​

# name = input("Enter your first and last name : ")
# space = name.find(" ")
# first_name = name[ : space]
# last_name = name [space + 1: ]
# print(f"Hi {first_name.capitalize()} {last_name.capitalize()}!")

#Formatting..

# name = "Isabel"
# height = 2.445666
# s = "Name: {1:10.2f}, height: {0}".format(name, height)
# print(s)

# strings = ["Hello", "World", "Python"]
# print(" ".join(strings))
# print(",".join(strings))
# print("\n".join(strings))
# print("-".join(strings))
# print("".join(strings))

# L = [1, 2, 2, 3]
# L2 = [4, 5]

# L.append(4)
# last_item = L.pop()
# index = L.index(2)
# count = L.count(2)
# L.extend(L2)
# combined_list = L + L2
# L.insert(1,2)
# L.remove(2)
# L.pop(2)

bird_counts = {'kea' : 1, 'weka' : 2, 'kiwi' : 3}
bird_counts.get('kea')
bird_counts.keys()
print(bird_counts.items())