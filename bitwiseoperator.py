# Python Practice Tasks: Bitwise Shift Operators (<< and >>)

print("===== Task 1 =====")
num = 5
print("5 << 1 =", num << 1)

print("\n===== Task 2 =====")
num = 32
print("32 >> 2 =", num >> 2)

print("\n===== Task 3 =====")
num = int(input("Enter a number for left shift by 3: "))
print(num, "<< 3 =", num << 3)

print("\n===== Task 4 =====")
num = int(input("Enter a number for right shift by 2: "))
print(num, ">> 2 =", num >> 2)

print("\n===== Task 5 =====")
print("10 << 1 =", 10 << 1)
print("10 << 2 =", 10 << 2)
print("10 << 3 =", 10 << 3)

print("\n===== Task 6 =====")
print("64 >> 1 =", 64 >> 1)
print("64 >> 2 =", 64 >> 2)
print("64 >> 3 =", 64 >> 3)

print("\n===== Task 7 =====")
num = int(input("Enter a number: "))
shift = int(input("Enter left shift count: "))
print(num, "<<", shift, "=", num << shift)

print("\n===== Task 8 =====")
num = int(input("Enter a number: "))
shift = int(input("Enter right shift count: "))
print(num, ">>", shift, "=", num >> shift)

print("\n===== Task 9 =====")
print("8 << 2 =", 8 << 2)
print("16 >> 1 =", 16 >> 1)
print("5 << 3 =", 5 << 3)

print("\n===== Task 10 =====")
numbers = [12, 25, 40, 50, 100]
for n in numbers:
    print(f"Binary of {n} =", bin(n))

print("\n===== Task 11 =====")
print("12 << 2 =", 12 << 2)
print("24 >> 2 =", 24 >> 2)
print("15 << 1 =", 15 << 1)

print("\n===== Task 12 =====")
numbers = [5, 10, 20, 50]
for n in numbers:
    print(
        f"{n}: {n}<<1 = {n<<1}, {n}*2 = {n*2}, Same = {(n<<1) == (n*2)}"
    )

print("\n===== Task 13 =====")
numbers = [18, 24, 50, 100]
for n in numbers:
    print(
        f"{n}: {n}>>1 = {n>>1}, {n}//2 = {n//2}, Same = {(n>>1) == (n//2)}"
    )

print("\n===== Extra Practice (Task 19) =====")
num = int(input("Enter a number: "))
print("Original Number :", num)
print("Left Shift by 1  :", num << 1)
print("Right Shift by 1 :", num >> 1)
print("Left Shift by 2  :", num << 2)
print("Right Shift by 2 :", num >> 2)