#Write a Python program to swap two numbers using a temporary variable and without using a temporary variable.

first = int(input("First integer: "))
second = int(input("Second integer: "))

a, b = first, second
temp = a
a = b
b = temp
print("With temporary variable:", a, b)

a, b = first, second  # Restore the original values
a, b = b, a
print("Without temporary variable:", a, b)