# n=5
# for i in range(n):
#     for j in range(n):
#         print("*",end="")
#     print("")

#Right Angle Triangle
# n=5
# for i in range(n):
#     for j in range(i+1):
#         print("*",end="")
#     print("")

#Inverted Right Angle Triangle
# n=5
# for i in range(n,0,-1):
#     for j in range(i):
#         print("*",end=" ")
#     print("")

#Diamond Pattern
# n=5
# for i in range(n):
#     for j in range(n-i-1):
#         print("",end=" ")
#     for j in range(2*i+1):
#         print("*",end="")
#     print()
# for i in range(n-2,-1,-1):
#     for j in range(n-i-1):
#         print("",end=" ")
#     for j in range(2*i+1):
#         print("*",end="")
#     print()

#Armstrong Number
# n=153
# original=n
# total=0
# while n>0:
#     d=n%10
#     total+=d**3
#     n//=10
# if original==total:
#     print("Armstrong Number")
# else:
#     print("Not a Armstrong Number") 

