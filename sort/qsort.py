def qsort(arr: list) -> list: 
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    print(pivot)
    left = [x for x in arr if x < pivot]
    middle = [pivot]
    right = [x for x in arr if x > pivot]
    return qsort(left) + middle + qsort(right)

array = [1,23,4,532,3,2324,1,-1,11]
sort_array = qsort(arr=array)
print(sort_array)
