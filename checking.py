def powerOf2OrNot(num):
    if num == 1:
        return True
    elif num <= 0:
        return False
    
    else: 
        if num % 2 == 0:
            return True
        else:
            return False
        
number = int(input("Enter the number: "))
print(powerOf2OrNot(number))

#Algorithm: Finding power of 2 using bitwise operator which is far efficient than the previous one

def powerOf2(n):
    #As the power of 2 will always have 1 set bit (and 0 is called as unset bit) so (n & (n - 1)) will always be 0.
    if n == 0:
        return False
    elif n & (n - 1) == 0:
        return True
    else:
        return False

print(powerOf2(number))
