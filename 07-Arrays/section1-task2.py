arr = [1,2,3,4,5]
print(arr)
arr[0] = arr[0] -1

print(arr)

arr[-1] = arr[-1] + 4
print(arr)

mid_n = arr[(len(arr) //2 )] * 2
arr[(len(arr) //2 )] = mid_n
print(arr)

