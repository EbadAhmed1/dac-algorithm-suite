import sys
import os

current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
sys.path.append(parent_dir)

from Part2.closest_pair_1d import closest_pair_1d
from Part2.karatsuba import karatsuba

def closest_pair_1d(A):
    if len(A) < 2:
        return None, None
    B = sorted(A)
    best = B[1] - B[0]
    pair = (B[0], B[1])
    for i in range(2, len(B)):
        d = B[i] - B[i-1]
        if d < best:
            best = d
            pair = (B[i-1], B[i])
    return pair, best

def karatsuba(x, y):
    if x < 10 or y < 10:
        return x * y
    m = max(len(str(x)), len(str(y)))
    m2 = m // 2
    high1 = x // (10**m2)
    low1 = x % (10**m2)
    high2 = y // (10**m2)
    low2 = y % (10**m2)
    z0 = karatsuba(low1, low2)
    z1 = karatsuba((low1 + high1), (low2 + high2))
    z2 = karatsuba(high1, high2)
    return (z2 * (10**(2 * m2))) + ((z1 - z2 - z0) * (10**m2)) + z0

# ------------------------------------------------

def run_closest_pair_analysis():
    print("\n" + "="*50)
    print("ANALYSIS: 1D Closest Pair Algorithm (Question 3)")
    print("="*50)
    
    for i in range(1, 11):
        filename = f"../Part2/project_inputs/closest_pair_input_{i:02d}.txt"
        try:
            with open(filename, 'r') as f:
                # Read the comma-separated string, split, and convert to integers
                points_str = f.read()
                points = [int(p.strip()) for p in points_str.split(',')]
            
            pair, distance = closest_pair_1d(points)
            
            print(f"Input {i:02d} (Size: {len(points)}):")
            print(f"  Closest Pair: {pair} | Distance: {distance}")
        except FileNotFoundError:
            print(f"Error: {filename} not found.")
        except Exception as e:
            print(f"Error processing {filename}: {e}")

def run_karatsuba_analysis():
    print("\n" + "="*50)
    print("ANALYSIS: Karatsuba Integer Multiplication (Question 3)")
    print("="*50)
    
    for i in range(1, 11):
        filename = f"../Part2/project_inputs/karatsuba_input_{i:02d}.txt"
        try:
            with open(filename, 'r') as f:
                # Read two numbers from two lines
                lines = f.readlines()
                num1 = int(lines[0].strip())
                num2 = int(lines[1].strip())
            
            result = karatsuba(num1, num2)
            
            print(f"Input {i:02d} (Digits: {len(str(num1))} x {len(str(num2))}):")
            # Print the first few and last few digits for large numbers
            result_str = str(result)
            if len(result_str) > 100:
                display_result = result_str[:40] + " ... " + result_str[-40:]
            else:
                display_result = result_str
            
            print(f"  Result: {display_result}")
        except FileNotFoundError:
            print(f"Error: {filename} not found.")
        except Exception as e:
            print(f"Error processing {filename}: {e}")


# --- Execute the analysis ---
run_closest_pair_analysis()
run_karatsuba_analysis()