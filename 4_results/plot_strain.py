import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

# Read the stress-strain data
data = np.loadtxt('stress_strain.txt', skiprows=1)  # Skip header line
strain = data[:, 0]
stress = data[:, 1]  # Stress in GPa (metal units: bars, convert if needed)

# Convert stress from bars to GPa if necessary
# For metal units, pressure is in bars, so divide by 10000 to get GPa
stress_gpa = stress / 10000.0

# Plot the full stress-strain curve
plt.figure(figsize=(10, 6))
plt.plot(strain * 100, stress_gpa, 'b-', linewidth=2, label='Stress-Strain Curve')
plt.xlabel('Strain (%)', fontsize=14)
plt.ylabel('Stress (GPa)', fontsize=14)
plt.title('Stress-Strain Curve for ZrO2', fontsize=16)
plt.grid(True, alpha=0.3)
plt.legend(fontsize=12)

# Calculate Young's modulus from the linear elastic region
# Typically the first 0.2-0.5% strain is linear elastic
linear_limit = 0.005  # Use first 0.5% strain for linear fit
linear_indices = np.where(strain <= linear_limit)[0]

if len(linear_indices) > 10:
    strain_linear = strain[linear_indices]
    stress_linear = stress_gpa[linear_indices]
    
    # Linear regression to find Young's modulus (slope)
    slope, intercept, r_value, p_value, std_err = stats.linregress(strain_linear, stress_linear)
    
    # Plot the linear fit
    plt.plot(strain_linear * 100, stress_linear, 'ro', markersize=4, label='Linear Elastic Region')
    plt.plot(strain_linear * 100, slope * strain_linear + intercept, 'r--', 
             linewidth=2, label=f'Linear Fit (E = {slope:.2f} GPa)')
    
    plt.legend(fontsize=12)
    
    print(f"\n{'='*50}")
    print(f"Young's Modulus Calculation Results")
    print(f"{'='*50}")
    print(f"Young's Modulus (E): {slope:.2f} GPa")
    print(f"R² value: {r_value**2:.6f}")
    print(f"Standard Error: {std_err:.4f} GPa")
    print(f"Linear region: 0 - {linear_limit*100:.2f}% strain")
    print(f"{'='*50}\n")
else:
    print("Warning: Not enough data points in linear region. Adjust linear_limit.")

plt.tight_layout()
plt.savefig('stress_strain_curve.png', dpi=300, bbox_inches='tight')
plt.show()

# Save results to file
with open('youngs_modulus_results.txt', 'w') as f:
    f.write(f"Young's Modulus Calculation for ZrO2\n")
    f.write(f"{'='*50}\n")
    f.write(f"Young's Modulus (E): {slope:.2f} GPa\n")
    f.write(f"R² value: {r_value**2:.6f}\n")
    f.write(f"Standard Error: {std_err:.4f} GPa\n")
    f.write(f"Linear region: 0 - {linear_limit*100:.2f}% strain\n")

print("Plot saved as 'stress_strain_curve.png'")
print("Results saved as 'youngs_modulus_results.txt'")
