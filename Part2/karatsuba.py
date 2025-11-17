# Function from Question1_Part_fgh_KleinbergExercises.py
def karatsuba(x, y):
    """Implements Karatsuba's algorithm for fast integer multiplication."""
    # if numbers are small, use standard multiplication
    if x < 10 or y < 10:
        return x * y
    
    # Determine the split point m2
    m = max(len(str(x)), len(str(y)))
    m2 = m // 2
    
    # Split the numbers
    high1 = x // (10**m2)
    low1 = x % (10**m2)
    high2 = y // (10**m2)
    low2 = y % (10**m2)
    
    # Three recursive calls
    z0 = karatsuba(low1, low2)
    z1 = karatsuba((low1 + high1), (low2 + high2))
    z2 = karatsuba(high1, high2)
    
    # Combine the results
    return (z2 * (10**(2 * m2))) + ((z1 - z2 - z0) * (10**m2)) + z0