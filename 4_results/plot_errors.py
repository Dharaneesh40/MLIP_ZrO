import matplotlib.pyplot as plt

def load_energy_from_cfg(filename, n=None):
    """
    Load energy values from a .cfg file with blocks like:
    BEGIN_CFG
      ...
      Energy
           -53.35069825
      ...
    END_CFG
    """
    energies = []
    with open(filename, 'r') as f:
        lines = f.readlines()
        for i, line in enumerate(lines):
            if line.strip() == "Energy":
                # The next line contains the actual energy value
                try:
                    value = float(lines[i + 1].strip())
                    energies.append(value)
                except (IndexError, ValueError):
                    continue
            if n and len(energies) >= n:
                break
    return energies


# Parameters
original_file = 'test_small.cfg'
calculated_file = 'test_errors.txt.0'
subset_size = 50  # number of entries to plot

# Load energy values
original_energy = load_energy_from_cfg(original_file, subset_size)
calculated_energy = load_energy_from_cfg(calculated_file, subset_size)

# Ensure same length
length = min(len(original_energy), len(calculated_energy))
original_energy = original_energy[:length]
calculated_energy = calculated_energy[:length]

# Calculate error
error = [c - o for c, o in zip(calculated_energy, original_energy)]

# Plotting
x = list(range(1, length+1))

plt.figure(figsize=(12, 6))
plt.plot(x, original_energy, 'b-o', label='Original Energy', linewidth=2)
plt.plot(x, calculated_energy, 'r-s', label='Calculated Energy', linewidth=2)
plt.xlabel('Data Point Index')
plt.ylabel('Energy')
plt.title('Energy Comparison: Original vs Calculated')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
