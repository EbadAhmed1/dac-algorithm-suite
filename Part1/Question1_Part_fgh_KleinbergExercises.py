def max_crossing_subarray(A,low,mid,high):
    left_sum=-10**18
    sum=0
    max_left=mid
    for i in range(mid,low-1,-1):
        sum+=A[i]
        if sum>left_sum:
            left_sum=sum
            max_left=i
    right_sum=-10**18
    sum=0
    max_right=mid+1
    for j in range(mid+1,high+1):
        sum+=A[j]
        if sum>right_sum:
            right_sum=sum
            max_right=j
    return (max_left,max_right,left_sum+right_sum)

def max_subarray_dc(A,low,high):
    if low==high:
        return low,high,A[low]
    mid=(low+high)//2
    l_low,l_high,l_sum = max_subarray_dc(A,low,mid)
    r_low,r_high,r_sum = max_subarray_dc(A,mid+1,high)
    c_low,c_high,c_sum = max_crossing_subarray(A,low,mid,high)
    if l_sum>=r_sum and l_sum>=c_sum:
        return l_low,l_high,l_sum
    elif r_sum>=l_sum and r_sum>=c_sum:
        return r_low,r_high,r_sum
    else:
        return c_low,c_high,c_sum

def karatsuba(x,y):
    if x<10 or y<10:
        return x*y
    m = max(len(str(x)),len(str(y)))
    m2 = m//2
    high1 = x//10**m2
    low1 = x%10**m2
    high2 = y//10**m2
    low2 = y%10**m2
    z0 = karatsuba(low1,low2)
    z1 = karatsuba((low1+high1),(low2+high2))
    z2 = karatsuba(high1,high2)
    return (z2*(10**(2*m2))) + ((z1-z2-z0)*(10**m2)) + z0

def binary_search_variant(arr,target):
    low=0
    high=len(arr)-1
    steps=0
    while low<=high:
        steps+=1
        mid=(low+high)//2
        if arr[mid]==target:
            return mid,steps
        elif arr[mid]<target:
            low=mid+1
        else:
            high=mid-1
    return -1,steps

def print_recurrences(n):
    print(f"Max-subarray recurrence: T(n)=2T(n/2)+Theta(n) -> Theta(n log n)")
    print(f"Karatsuba recurrence: T(n)=3T(n/2)+Theta(n) -> Theta(n^{1.585}) (approx)")
    print(f"Binary-search recurrence: T(n)=T(n/2)+Theta(1) -> Theta(log n)")

if __name__=="__main__":
    A=[13,-3,-25,20,-3,-16,-23,18,20,-7,12,-5,-22,15,-4,7]
    print(max_subarray_dc(A,0,len(A)-1))
    print(karatsuba(12345678,87654321))
    arr=list(range(0,100,2))
    print(binary_search_variant(arr,42))
    print_recurrences(16)
