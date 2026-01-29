#24331A05D4
#Sum of elements in a list
numbers=[]
n=int(input("Enter number of elements in list:"))
print("Enter the elements:")
for i in range(n):
    numbers.append(int(input()))
print("The list is:",numbers)
print("The sum of elements in list:",sum(numbers))