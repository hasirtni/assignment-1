x=str(input("enter a string"))
l=len(x)
result = "Unique"
for i in range(0,l):
    a=x[i]
    for j in range(0,l):
        if (a == x[j]):
            if (i!=j):
                result = "Not unique"
                break

print (result)
