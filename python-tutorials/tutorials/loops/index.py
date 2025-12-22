list = [1,2,3]

for item in list:
    print(item)

#looping through a string

s = "abcd"

for c in s:
    print(c)

# break a loop

for c in s:
    print(c)
    if c == 'b':
        break

# continue a loop

for c in s:
    if c == 'b':
        continue
    print(c)

# to loop through a range, we can use range function
# first parameter is from where the range starts . By default it is zero
# second parameter till where it should run
# third is the jump in the range

for x in range(2,6,3):
    print("\n",x)

# else is usedd in for loop when loop is finished

for d in range(1,10,1):
    print("\t",d)
else:
    print("Finally Done")

for a in range(5):
    for b in range(5):
        print(a,b)