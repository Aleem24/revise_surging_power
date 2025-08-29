def dec2Bin(num):
    if num == 0:
        return "0"
    binary = ""
    while (num > 0):
        binary += str(num % 2)
        num //= 2
    return binary 

dec_number = int(input("Enter the first number: "))

print(dec2Bin(dec_number)[::-1])

