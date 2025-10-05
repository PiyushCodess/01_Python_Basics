import numpy as np
num_arr = np.array([1,2,3,4,5])
str_arr = np.array(['a','b','c'])

print("sum:", num_arr.sum())
print("mean:", num_arr.mean())
print("median:", np.median(num_arr))
print("max:", num_arr.max(), "min:", num_arr.min())

arr = np.arange(5)
arr = np.append(arr, [10])
arr = np.insert(arr, 2, 99)
arr = np.sort(arr)
print("final arr:", arr)
