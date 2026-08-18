a = input("enter a number")

count = {}

for x in a:
    if x in count:
       count[x] = count[x] + 2
    else:
       count[x] = 1

print(count)
