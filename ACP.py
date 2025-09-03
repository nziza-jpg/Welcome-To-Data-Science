import numpy as np

arr = np.linspace(0, 9, 10, dtype=int)   
print("Original Array:", arr)

arr_modified = np.where(arr % 2 == 1, -1, arr)
print("Modified Array (odd → -1):", arr_modified)

arr_2d = arr.reshape(2, -1)   
print("2D Array:\n", arr_2d)

even_sum = sum(x for x in arr if x % 2 == 0)
print("Sum of even numbers:", even_sum)
