import numpy as np
from numpy import random

data_type = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
new_data = np.reshape(data_type, (4, 3))

print("Old data:")
print(data_type)

print("Reshaped data:")
print(new_data)

print("Sorted data:")
for x in data_type:
    print(x)

print("Joined data:")
n1 = [1, 2, 3]
n2 = [4, 5, 6]
print(np.concatenate((n1, n2)))

print("Searching array:")
n = np.array([1, 2, 3, 2, 2, 4, 5, 2, 2, 6, 2, 7])
x = np.where(n == 2)
print(x)

print("Random array:")
x = random.randint(100)
print(x)