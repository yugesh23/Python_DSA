# n=5
# for i in range(n):
#     for j in range(n):
#         print("*", end="")
#     print()

# n=5
# for i in range(n):
#     for j in range(i+1):
#         print("*", end="")
#     print()

# n=5
# for i in range(n,0):
#     for j in range(i+1):
#         print("*", end="")
#     print()

n = 4

for i in range(1, 2 * n):
    if i <= n:
        stars = i
    else:
        stars = 2 * n - i

    print(" " * abs(n - stars), end="")
    print("* " * stars)

