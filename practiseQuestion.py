# Q. Return Pair in list with target Sum

arr = [2,7,11,15]
target = 26
value = []

for i in range(0,len(arr)):
    if value:
        break
    for j in range(i+1,len(arr)):
        if arr[i] + arr[j] == target:
            value.append(arr[i])
            value.append(arr[j])

print(value)






