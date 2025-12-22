# variables can be declared without providing the data type
# remember there is no need to add semicolons
x = 5
y = 10

print(x + y)

#if you want to give explicit datatype , you can use type casting

x = int(5)

print(type(x))

# you can assign values in a single to multiple variables

x,y,z = 10,20,30

print(x,y,z)

# you can also assign a single value to multiple variables

a=b=c = 10

print(a,b,c)

list = [1, 2, 3,4,5,6,7,8,9]

#Access list items

#1 you can access any item using index

print(list[1])

#2 you can access by giving negative index also. For example if we give -1 it will give the last element

print(list[-1])
print(list[-2])

#3 you can give a range also .It is from i to j - 1

print(list[0: 5]) 

# you can give one value in the range. For example: list[:4]. It will start from beginning

print(list[: 5])
print(list[3:])

# you can also check if item exist in array or not

if 1 in list:
    print("Present Sir")

# you can replace a value by accessing the index

list[0] = 100

print(list)

list[2:5] = [300,400,500]
print(list)
 
#what if you give less items to replace than given range.
#it will replace the range with single item here. 

list[2:5] = [1000]
print(list)

#what if we give more items to add than give range

list[2:3] = [25,25,25]
print(list)

#lets insert a new item

list.insert(0,100000)
print(list)

#to add an item in the end, use append method

list.append(1235)
print(list)

#if we want to combine two arrays or iterables with array , use extend

list2 = [2,3,4,5,6,78]

list.extend(list2)

print(list)

#tubles or dictonary can also be extended

tuple = (44,55,66)

list.extend(tuple)
print(list)

dict = {"1":{"1":1}}

list.extend(dict)
print(list)


#len of the list

print(len(list))