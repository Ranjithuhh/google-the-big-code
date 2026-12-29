"""Five beginner programming and logic exercises."""

# 1. Input/output and type conversion
raw_value = "24"
number = int(raw_value)
print("1. Converted number:", number)

# 2. Conditional: pass/fail using a sample mark
mark = 76
if 0 <= mark <= 100:
    print("2.", "Pass" if mark >= 50 else "Fail")
else:
    print("2. Invalid mark")

# 3. Loop: print the first five natural numbers
print("3.", end=" ")
for i in range(1, 6):
    print(i, end=" ")
print()

# 4. Sum of even numbers from 1 to 10
even_sum = 0
for i in range(1, 11):
    if i % 2 == 0:
        even_sum += i
print("4. Sum of even numbers:", even_sum)

# 5. Count digits in a positive integer
value = 58321
digit_count = len(str(abs(value)))
print("5. Digit count:", digit_count)
