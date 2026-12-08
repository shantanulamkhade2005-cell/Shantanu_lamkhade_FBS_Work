def UpperCase(strings):
    return [s.upper() for s in strings]

words = ["python","java"]
list = UpperCase(words)

print("Original list:", words)
print("Uppercase list:", list)