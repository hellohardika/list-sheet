# Given an array compute the sum of all elements.
#  Input :
# A=[1,2,3,4,5]
#  Output:
#  15

A = list(map(int, input("Enter the elements of array: ").split()))

sum = 0   

for i in A:
    sum += i   

print("Sum of array elements:", sum)

 