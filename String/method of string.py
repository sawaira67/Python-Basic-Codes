print("10".isalnum())
print("Hello123".isalnum())   # True (letters + numbers)
print("Python".isalnum())     # True (only letters)
print("12345".isalnum())      # True (only digits)
print("Hello World".isalnum())# False (contains space)
print("Hi!".isalnum())        # False (contains special char '!')
print("".isalnum())           # False (empty string)
print("Sawaira".isalpha())
print("10.598".isdecimal())
print("57".isdecimal())
print("57".isdigit())
print("SAWAIRa".islower())
print("SAWAIRa".isupper())
print("sawaira".islower())
a="apple"
a=a.upper()
print(a)
b="ManGo"
b=b.upper()
print(b)

# Default: removes spaces
text = "   Hello World   "
print(text.strip())  
# Output: "Hello World"

# Remove newlines
text = "\n\nHello\n"
print(text.strip())  
# Output: "Hello"

# Remove specific characters
text = "!!!Hello World!!!"
print(text.strip("!"))  
# Output: "Hello World"

# Remove multiple characters
text = "xxHello Worldyy"
print(text.strip("xy"))  
# Output: "Hello World"
# Purpose of strip()

'''Removes leading (from the start) and trailing (from the end) characters from a string.

By default → it removes whitespace (spaces, tabs, newlines).

But → you can also tell it which characters to remove.'''