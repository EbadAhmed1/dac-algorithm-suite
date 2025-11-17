def count_inversions(A):
    def sort_count(arr):
        n=len(arr)
        if n<=1:
            return arr,0
        m=n//2
        L,invL=sort_count(arr[:m])
        R,invR=sort_count(arr[m:])
        merged=[]
        i=j=0
        inv=0
        while i<len(L) and j<len(R):
            if L[i]<=R[j]:
                merged.append(L[i]); i+=1
            else:
                merged.append(R[j]); j+=1
                inv += len(L)-i
        if i<len(L):
            merged.extend(L[i:])
        if j<len(R):
            merged.extend(R[j:])
        return merged, inv+invL+invR
    _,c=sort_count(list(A))
    return c

def recurrence_print(n):
    def T(k):
        if k<=1:
            return 1
        left=k//2
        right=k-left
        val = T(left)+T(right)+k
        print(f"T({k}) = T({left}) + T({right}) + {k} -> {val}")
        return val
    return T(n)

if __name__=="__main__":
    A=[2,4,1,3,5]
    print(count_inversions(A))
    print("Recurrence trace for n=8:")
    print(recurrence_print(8))
