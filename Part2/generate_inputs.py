import random
import os


if not os.path.exists("project_inputs"):
    os.makedirs("project_inputs")

def generate_closest_pair_inputs():
    """Generates 10 array inputs (size > 100) for the 1D Closest Pair problem."""
    print("Generating Closest Pair 1D inputs...")
    for i in range(1, 11):
        
        n = random.randint(101, 150)

        # Generate random integers (points)

        points = [random.randint(1, 100000) for _ in range(n)]
        
        filename = f"project_inputs/closest_pair_input_{i:02d}.txt"
        with open(filename, 'w') as f:
        
            f.write(','.join(map(str, points)))
        print(f"  Generated {filename} (Size: {n})")

def generate_karatsuba_inputs():
    """Generates 10 pairs of large integers (total digits > 100) for Karatsuba's algorithm."""
    print("Generating Karatsuba inputs...")
    for i in range(1, 11):
        
        # Ensure the total number of digits is > 100.

        digits1 = random.randint(51, 60)
        digits2 = random.randint(51, 60)
        

        num1_str = str(random.randint(1, 9)) + ''.join([str(random.randint(0, 9)) for _ in range(digits1 - 1)])
        num2_str = str(random.randint(1, 9)) + ''.join([str(random.randint(0, 9)) for _ in range(digits2 - 1)])
        
        filename = f"project_inputs/karatsuba_input_{i:02d}.txt"
        with open(filename, 'w') as f:
    
            f.write(f"{num1_str}\n{num2_str}")
        print(f"  Generated {filename} (Digits: {digits1} x {digits2})")

# Run the generation
generate_closest_pair_inputs()
generate_karatsuba_inputs()