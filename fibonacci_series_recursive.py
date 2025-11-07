n = int(input("Enter how many Fibonacci numbers you want: "))

a, b = 0, 1
step_count = 0


print("Fibonacci Series:")

for i in range(n):
    print(a, end=" ")
    
    # Calculate next value
    c = a + b
    a = b
    b = c

    step_count += 1   # Count each step

print("\nTotal Steps:", step_count)
