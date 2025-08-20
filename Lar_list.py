n = int(input("Enter size of array: "))
arr = []

print("Enter elements:")
for i in range(n):
    arr.append(int(input()))

max_num = arr[0]  # assume first element is max
for num in arr[1:]:
    if num > max_num:
        max_num = num

print("Largest element =", max_num)
