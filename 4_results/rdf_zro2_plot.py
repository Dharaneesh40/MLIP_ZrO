import numpy as np
import matplotlib.pyplot as plt

def plot_rdf():
    """
    Loads and plots the three RDF files (Zr-Zr, Zr-O, O-O)
    from the LAMMPS simulation.
    """
    
    # --- Configuration ---
    
    # List of files, their corresponding labels, and colors
    plot_info = [
        {
            "file": "rdf_ZrZr.dat",
            "label": "Zr-Zr",
            "color": "#0072B2"  # A nice blue
        },
        {
            "file": "rdf_ZrO.dat",
            "label": "Zr-O",
            "color": "#009E73"  # A nice green
        },
        {
            "file": "rdf_OO.dat",
            "label": "O-O",
            "color": "#D55E00"  # A nice red/orange
        }
    ]
    
    plt.style.use('seaborn-v0_8-whitegrid')
    fig, ax = plt.subplots(figsize=(10, 6))

    print("--- Plotting RDF ---")

    # --- Load and Plot Data ---
    
    for item in plot_info:
        filename = item["file"]
        try:
            # Load the data. 
            # LAMMPS fix ave/time output has comment lines starting with '#'
            # We assume the file has 4 columns: Bin, r, g(r), coord
            # We want column 1 (r) and column 2 (g(r))
            data = np.loadtxt(filename, comments='#')

            # Check if data has the expected shape
            if data.ndim == 2 and data.shape[1] >= 3:
                r = data[:, 1]    # Column 2 (index 1) is r
                g_r = data[:, 2]  # Column 3 (index 2) is g(r)
                
                ax.plot(r, g_r, label=item["label"], color=item["color"], linewidth=2.5)
                print(f"Successfully loaded and plotted '{filename}'")
            else:
                print(f"Warning: Could not parse '{filename}'. Unexpected data format.")

        except FileNotFoundError:
            print(f"Error: File not found '{filename}'. Skipping.")
        except Exception as e:
            print(f"Error loading '{filename}': {e}. Skipping.")

    # --- Customize Plot ---
    
    # Add a horizontal line at g(r) = 1 (ideal gas reference)
    ax.axhline(1.0, color='gray', linestyle='--', linewidth=1.0, label='g(r) = 1 (ideal gas)')

    ax.set_title('Radial Distribution Function (RDF) for ZrO₂ at 1200 K', fontsize=16)
    ax.set_xlabel('Distance, $r$ (Å)', fontsize=14)
    ax.set_ylabel('g(r)', fontsize=14)
    
    # Set reasonable x-axis limits (e.g., 0 to 8 Å)
    # You can adjust this as needed based on your rcut
    ax.set_xlim(0, 8.0)
    ax.set_ylim(bottom=0)
    
    ax.legend(fontsize=12)
    plt.tight_layout()
    
    # --- Save and Show Plot ---
    output_filename = "rdf_plot.png"
    plt.savefig(output_filename, dpi=300)
    print(f"\nPlot saved as '{output_filename}'")
    
    plt.show()

if __name__ == "__main__":
    plot_rdf()