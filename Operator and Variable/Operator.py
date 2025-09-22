#arithmetic operator(+,-,*,/)
#assignment operator(=)
#arithmetic assignment operator(+=,-=,*=,/=)
#comparison operator(==,<=,>=,!=,<,>)
#logical operator(and,or,not)
# Arithmetic Operators
a = 7
b = 5
print("Arithmetic Operators:")
print(f"Addition: {a + b}")
print(f"Subtraction: {a - b}")
print(f"Multiplication: {a * b}")
print(f"Division: {a / b}")
print("-" * 40)

# Assignment Operator
x = 5
print("Assignment Operator:")
print(f"x is assigned the value: {x}")
print("-" * 40)

# Arithmetic Assignment Operators
x += 2  # x = x + 2
print("Arithmetic Assignment Operators:")
print(f"x after += 2: {x}")
x *= 3  # x = x * 3
print(f"x after *= 3: {x}")
x -= 4  # x = x - 4
print(f"x after -= 4: {x}")
x /= 2  # x = x / 2
print(f"x after /= 2: {x}")
print("-" * 40)

# Comparison Operators
print("Comparison Operators:")
print(f"Is a equal to b? {a == b}")
print(f"Is a not equal to b? {a != b}")
print(f"Is a greater than b? {a > b}")
print(f"Is a less than or equal to b? {a <= b}")
print("-" * 40)

# Logical Operators
is_journal_ready = True
is_caption_written = False

print("Logical Operators:")
print(f"Ready to publish? {is_journal_ready and is_caption_written}")
print(f"Need to write caption? {not is_caption_written}")
print(f"Can proceed with either? {is_journal_ready or is_caption_written}")