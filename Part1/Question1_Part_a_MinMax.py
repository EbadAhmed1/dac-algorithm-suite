def minmax_dc(A):
    def rec(l,r):
        if l==r:
            return A[l],A[l]
        m=(l+r)//2
        mn1,mx1=rec(l,m)
        mn2,mx2=rec(m+1,r)
        mn = mn1 if mn1<mn2 else mn2
        mx = mx1 if mx1>mx2 else mx2
        return mn,mx
    if not A:
        raise ValueError("empty")
    return rec(0,len(A)-1)

def comparisons_recurrence(n):
    cache={}
    def C(k):
        if k<=1:
            return 0
        if k in cache:
            return cache[k]
        left=k//2
        right=k-left
        val = C(left)+C(right)+2
        cache[k]=val
        print(f"C({k}) = C({left}) + C({right}) + 2 -> {val}")
        return val
    return C(n)

if __name__=="__main__":
    A=[3,1,9,4,7,2,8,5]
    print(minmax_dc(A))
    print("Recurrence evaluations for n=8:")
    print(comparisons_recurrence(8))