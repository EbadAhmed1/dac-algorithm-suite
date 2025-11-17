import tkinter as tk
from tkinter import filedialog, ttk
import sys
import os

# --- 1. Path Fix to Import Modules from Part2 ---
current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(current_dir) 

# Add the project root to the system path to allow 'Part2' module import
if project_root not in sys.path:
    sys.path.append(project_root)

try:
    
    from Part2.closest_pair_1d import closest_pair_1d
    from Part2.karatsuba import karatsuba
except ImportError:
    print("Error: Could not import algorithms from Part2. Check your file path configuration.")
    sys.exit(1)



class AlgorithmGUI(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Algorithms Project: D&C Analysis")
        self.geometry("800x600")
        
        self.filename = ""
        self.algorithm_var = tk.StringVar(self)
        self.algorithm_var.set("Closest Pair 1D") # Default value
        
        self.create_widgets()

    def create_widgets(self):
        """Sets up the layout and UI elements."""
        
        control_frame = ttk.Frame(self, padding="10")
        control_frame.pack(fill='x')

        # Algorithm Selection
        ttk.Label(control_frame, text="Select Algorithm:").pack(side='left', padx=5, pady=5)
        algorithm_choices = ["Closest Pair 1D", "Karatsuba Multiplication"]
        ttk.OptionMenu(control_frame, self.algorithm_var, self.algorithm_var.get(), *algorithm_choices).pack(side='left', padx=10, pady=5)

        # File Selection Button
        ttk.Button(control_frame, text="Select Input File", command=self.select_file).pack(side='left', padx=10, pady=5)
        
        # Run Button
        ttk.Button(control_frame, text="Run Analysis", command=self.run_algorithm).pack(side='left', padx=10, pady=5)

        self.file_label = ttk.Label(control_frame, text="No file selected.", foreground="blue")
        self.file_label.pack(side='left', padx=10, pady=5)

        # --- Output Display (Bottom) ---
        ttk.Label(self, text="Algorithm Working / Result:", font=('Arial', 12, 'bold')).pack(pady=(10, 0))
        
        self.output_text = tk.Text(self, wrap='word', height=25, width=90, state='disabled', font=('Courier', 10))
        self.output_text.pack(pady=10, padx=20)
        
        # Add scrollbar
        scrollbar = ttk.Scrollbar(self, command=self.output_text.yview)
        scrollbar.pack(side='right', fill='y')
        self.output_text['yscrollcommand'] = scrollbar.set

    def select_file(self):
        """Opens a dialog to select an input file."""
        initial_dir = os.path.join(project_root, 'Part2', 'project_inputs')
        
        self.filename = filedialog.askopenfilename(
            initialdir=initial_dir,
            title="Select Input File",
            filetypes=(("Text files", "*.txt"), ("All files", "*.*"))
        )
        if self.filename:
            display_path = os.path.join(os.path.basename(os.path.dirname(self.filename)), os.path.basename(self.filename))
            self.file_label.config(text=f"Selected: {display_path}")
        else:
            self.file_label.config(text="No file selected.")

    def run_algorithm(self):
        """Reads input file and runs the selected algorithm."""
        self.update_output("--- Running Algorithm ---\n", clear=True)
        
        if not self.filename:
            self.update_output("Error: Please select an input file first.")
            return

        selected_algo = self.algorithm_var.get()
        
        try:
            with open(self.filename, 'r') as f:
                content = f.read().strip()
            
            if selected_algo == "Closest Pair 1D":
                self.run_closest_pair(content)
            elif selected_algo == "Karatsuba Multiplication":
                self.run_karatsuba(content)
                
        except Exception as e:
            self.update_output(f"\nFATAL ERROR: Could not read or process file: {e}")

    def run_closest_pair(self, content):
        """Executes the Closest Pair 1D algorithm."""
        self.update_output("Algorithm: Closest Pair of Points (1D)\n")
        
        try:
            points = [int(p.strip()) for p in content.split(',')]
            
            self.update_output(f"Input Array Size (n): {len(points)}")
            self.update_output(f"Input Array Sample: {str(points[:10])}...\n")
            
            pair, distance = closest_pair_1d(points)
            
            self.update_output("\n--- RESULTS ---\n")
            self.update_output(f"Distance: {distance}")
            self.update_output(f"Closest Pair: {pair}")
            self.update_output(f"\nTime Complexity: O(n log n) due to the initial sort.")
            
        except ValueError:
            self.update_output("Error: Invalid input format. Expected comma-separated integers.")

    def run_karatsuba(self, content):
        """Executes the Karatsuba Multiplication algorithm."""
        self.update_output("Algorithm: Karatsuba Integer Multiplication\n")
        
        try:
            num1_str, num2_str = content.split('\n')
            num1 = int(num1_str)
            num2 = int(num2_str)

            self.update_output(f"Number 1 Digits (n1): {len(num1_str)}")
            self.update_output(f"Number 2 Digits (n2): {len(num2_str)}")
            self.update_output(f"Input N1 Sample: {num1_str[:20]}...")
            self.update_output(f"Input N2 Sample: {num2_str[:20]}...\n")
            
            result = karatsuba(num1, num2)
            
            result_str = str(result)
            self.update_output("\n--- RESULTS ---\n")
            self.update_output(f"Total Digits in Result: {len(result_str)}")
            self.update_output(f"Product: {result_str[:40]}...{result_str[-40:]}")
            self.update_output(f"\nTime Complexity: O(n^1.585) (n = max digits).")

        except ValueError:
            self.update_output("Error: Invalid input format. Expected two large integers separated by a newline.")

    def update_output(self, message, clear=False):
        """Helper function to update the text box."""
        self.output_text.config(state='normal')
        if clear:
            self.output_text.delete('1.0', tk.END)
        self.output_text.insert(tk.END, message + "\n")
        self.output_text.config(state='disabled')
        self.output_text.see(tk.END) 

if __name__ == "__main__":
    app = AlgorithmGUI()
    app.mainloop()