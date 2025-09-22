#Newline
a="My name is Mark.\nI read in class 12"
print(a)
#Backslash
b="He is a good boy\\"
print(b)
#Tab
print("He is studing\t.")
#Backspace
print("I am writingg\b an essay")
#Octal Value
print("\101")
#hex Value
print("\x41")


# Difference between Hexadecimal and Octal

# 1. Number System Base
#    Octal → Base 8 (digits 0–7)
#    Hex   → Base 16 (digits 0–9 and A–F)

# 2. How Many Digits It Uses
#    Octal → 3 bits represent 1 digit (2³ = 8)
#    Hex   → 4 bits represent 1 digit (2⁴ = 16)

# 3. Compactness
#    Hex is shorter and more compact than Octal.
#    Example: Decimal 255 → Octal = 377, Hex = FF

# 4. Use in Programming
#    Octal → older systems, file permissions (e.g., chmod 755 in Linux)
#    Hex   → modern use, colors in CSS (#FF5733), memory addresses, Unicode

# 5. Python Escape Sequences
#    Octal escape: \ooo  (1–3 digits) → print("\141") → 'a'
#    Hex escape:   \xhh  (2 digits)   → print("\x61") → 'a'

# Memory trick:
#    Octal = 8 (Old school)
#    Hex   = 16 (High power, modern use)
print("Hello\rWorld")
# Example: print("Hello\rWorld")
#
# Step 1: "Hello" prints normally → Hello
#
# Step 2: \r (carriage return) moves the cursor
#         back to the start of the same line (before 'H').
#
# Step 3: "World" prints starting at the beginning,
#         overwriting the characters of "Hello":
#         H → W
#         e → o
#         l → r
#         l → l
#         o → d
#
# Final output: World
#
# Note:
# If the new word is shorter, leftover characters remain.
# Example: print("Hello\rHi") → "Hillo"
