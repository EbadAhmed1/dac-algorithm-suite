# Function from Question1_Part_e_ClosestPair1D.py
def closest_pair_1d(A):
    """Finds the closest pair of points and their distance in a 1D array."""
    if len(A) < 2:
        raise ValueError("need at least 2")
    # Sorting is the key step (O(n log n))
    B = sorted(A)
    best = B[1] - B[0]
    pair = (B[0], B[1])
    # Linear scan for the minimum difference (O(n))
    for i in range(2, len(B)):
        d = B[i] - B[i-1]
        if d < best:
            best = d
            pair = (B[i-1], B[i])
    return pair, best