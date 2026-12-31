# # Extraction of Digits using loops: 

# n = int(input("Enter a number here: "))

# while n > 0:
#     digit = n % 10
#     print(digit)
#     n = n // 10
    
# Count of digits: 

n = int(input("Enter a number here: "))

count = 0

while n > 0:
    digit = n % 10
    count += 1
    n = n // 10
print(count)
    
    
