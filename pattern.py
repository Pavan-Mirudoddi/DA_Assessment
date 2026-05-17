#SECTION C :- Pattern Programming 

#/*Write a program to print the following diamond star pattern for n = 5.
#    *
#   ***
#  *****
# *******
#*********
# *******
#  *****
#   ***
#    *
n = 5
for i in range(n):
    print(" " * (n - i - 1) + "*" * (2 * i + 1))
for i in range(n - 2, -1, -1):
    print(" " * (n - i - 1) + "*" * (2 * i + 1))
    
#Question 2 – Number Pattern
#Write a program to print the following pattern:
#1
#1 2
#1 2 3
#1 2 3 4
#1 2 3 4 5
n=5
for i in range(1,n+1):
    for j in range(i):
        print(i,end="")
    print()


