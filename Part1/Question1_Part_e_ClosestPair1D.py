def closest_pair_1d(A):
    if len(A)<2:
        raise ValueError("need at least 2")
    B=sorted(A)
    best=B[1]-B[0]
    pair=(B[0],B[1])
    for i in range(2,len(B)):
        d=B[i]-B[i-1]
        if d<best:
            best=d
            pair=(B[i-1],B[i])
    return pair,best

def recurrence_sort(n):
    print(f"Sorting recurrence: S(n) = 2S(n/2) + cn -> Theta(n log n)")
if __name__=="__main__":
    A=[9,1,5,3,12,7]
    print(closest_pair_1d(A))
    recurrence_sort(len(A))
