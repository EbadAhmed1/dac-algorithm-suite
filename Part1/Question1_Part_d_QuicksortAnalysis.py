def quicksort(arr):
    if len(arr)<=1:
        return arr
    pivot=arr[len(arr)//2]
    left=[x for x in arr if x<pivot]
    mid=[x for x in arr if x==pivot]
    right=[x for x in arr if x>pivot]
    return quicksort(left)+mid+quicksort(right)

def recurrence_best(n):
    print(f"Best-case recurrence: T(n) = 2T(n/2) + cn -> Theta(n log n)")
def recurrence_worst(n):
    print(f"Worst-case recurrence: T(n) = T(n-1) + cn -> Theta(n^2)")

if __name__=="__main__":
    arr=[5,3,8,4,2,7,1,6]
    print(quicksort(arr))
    recurrence_best(len(arr))
    recurrence_worst(len(arr))
