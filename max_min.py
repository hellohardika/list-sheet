# Max and Min of an Array
# Take input an array A of size N and write a program to print maximum and minimum
# elements of the input array .Here N represents the length of the array .
# Input :
# A=[1 2345]



arr = list(map(int, input().split()))
max=arr[0]
min=arr[0]
for i in range(0,len(arr)):
    if arr[i]> max:
        max=arr[i]
    if arr[i]<min:
        min=arr[i]
print(max)
print(min)