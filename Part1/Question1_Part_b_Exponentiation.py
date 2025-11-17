def power(a,n):
    if n==0:
        return 1
    if n==1:
        return a
    if n%2==0:
        t=power(a,n//2)
        return t*t
    else:
        t=power(a,(n-1)//2)
        return t*t*a

def multiplications_recurrence(n):
    cache={}
    def M(k):
        if k<=1:
            return 0
        if k in cache:
            return cache[k]
        if k%2==0:
            val = M(k//2)+1
            print(f"M({k}) = M({k//2}) + 1 -> {val}")
        else:
            val = M((k-1)//2)+2
            print(f"M({k}) = M(({k}-1)//2) + 2 -> {val}")
        cache[k]=val
        return val
    return M(n)

if __name__=="__main__":
    print(power(2,13))
    print("Multiplication recurrence for n=13:")
    print(multiplications_recurrence(13))
