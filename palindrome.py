# To check whether the number is palindrome or not: 

num = int(input("Enter a number here: "))

pal = num

output = 0

while pal > 0:
    digit = pal % 10
    output = output * 10 + digit
    
    pal = pal // 10
    
if num == output:
    print("Number is Palindrome", output)
else: 
    print("Number is not Palindrome", output)

    