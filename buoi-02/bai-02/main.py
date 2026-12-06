n = int(input())
if n < 0:
    print("INVALID")
else:
    product = 1
    for number in range(2, n + 1):
        product *= number
    print(product)
