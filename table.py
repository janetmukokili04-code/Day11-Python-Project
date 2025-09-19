# multiplication_table.py

num = int(input("Enter a number: "))

print(f"\nMultiplication Table for {num}:")
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")


print("\nBonus: Multiplication Tables from 1 to 5")
for n in range(1, 6):   # Outer loop (numbers 1–5)
    print(f"\nTable for {n}:")
    for i in range(1, 11):  # Inner loop (1–10)
        print(f"{n} x {i} = {n * i}")
