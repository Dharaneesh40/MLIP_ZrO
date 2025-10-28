# plot_unique_f_values.py

import re
import matplotlib.pyplot as plt

input_file = "training_loss.txt"

# Regular expression to extract the number after f=
pattern = re.compile(r"f\s*=\s*([-+]?\d*\.\d+|\d+)")

f_values = []

# Read and extract f-values
with open(input_file, "r") as infile:
    for line in infile:
        if line.startswith("BFGS iter"):
            match = pattern.search(line)
            if match:
                f_values.append(float(match.group(1)))

# Remove duplicates while preserving order
unique_f_values = []
seen = set()
for val in f_values:
    if val not in seen:
        seen.add(val)
        unique_f_values.append(val)

# --- Plot 1: All unique f-values ---
plt.figure(figsize=(10, 5))
plt.plot(unique_f_values, linestyle='-', color='orange',linewidth=3)
plt.title("All Unique BFGS f-values")
plt.xlabel("Iteration index (order in file)")
plt.ylabel("f value")
plt.grid(True)
plt.tight_layout()
plt.show()

# --- Plot 2: Last 300 f-values ---
if len(unique_f_values) > 300:
    last_300 = unique_f_values[-300:]
else:
    last_300 = unique_f_values

plt.figure(figsize=(10, 5))
plt.plot(last_300, linestyle='-', color='r',linewidth=3)
plt.title("Last 300 Unique BFGS f-values")
plt.xlabel("Iteration index (last 300)")
plt.ylabel("f value")
plt.grid(True)
plt.tight_layout()
plt.show()
