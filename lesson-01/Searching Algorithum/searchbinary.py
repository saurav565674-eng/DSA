def SearchTree(arr,key):
    low,high=0,len(arr)-1
    while low<=high:
        mid=(low+high)//2
        if arr[mid] ==key:
            return mid
        elif arr[mid]<key:
            low=mid+1
        else:
            high=mid-1

    return -1
numbers=[5,9,17,23,25,45,59,63,71,89]
print(SearchTree(numbers,59))