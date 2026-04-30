try:
    limit = int(input("Enter a number to find all odd numbers below it: "))

    odd_list = [num for num in range(limit) if num % 2 != 0]

    print(f"List of odd numbers under {limit}: {odd_list}")

except ValueError:
    print("Please enter a valid integer.")

print("-" * 30)

fruits = ["apple", "banana", "cherry", "kiwi", "mango"]

updated_fruits = [fruit.capitalize() for fruit in fruits]

print(f"Original list: {fruits}")
print(f"Updated list:  {updated_fruits}")