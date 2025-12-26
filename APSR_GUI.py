import tkinter as tk
from tkinter import filedialog, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

import numpy as np
import pandas as pd
import os
import webbrowser

from Analysis_logic import analysis

# ----------------------------
# File loaders
# ----------------------------



def update_airfoil_plot():
    ax.clear()

    if airfoil_data is None:
        ax.text(
            0.5, 0.5,
            "No Airfoil",
            ha="center",
            va="center",
            fontsize=12,
            transform=ax.transAxes
        )
        ax.set_xticks([])
        ax.set_yticks([])
    else:
        x = airfoil_data[:, 0]
        y = airfoil_data[:, 1]

        ax.plot(x, y, "-k")
        ax.set_aspect("equal", adjustable="box")
        ax.set_title("Airfoil Geometry")
        ax.set_xlabel("x")
        ax.set_ylabel("y")

    canvas.draw()

def update_stress_plot():
    for ax in axs:
        ax.clear()

    if stress_data is None:
        axs[1].text(
            0.5, 0.5,
            "No Stress Data",
            ha="center",
            va="center",
            fontsize=12,
            transform=axs[1].transAxes
        )
        for ax in axs:
            ax.set_xticks([])
            ax.set_yticks([])

    else:
        y = stress_data[:, 0]

        shear_p = stress_data[:, 1]
        bend_p  = stress_data[:, 2]
        tors_p  = stress_data[:, 3]

        shear_m = stress_data[:, 4]
        bend_m  = stress_data[:, 5]
        tors_m  = stress_data[:, 6]

        # --- Shear ---
        axs[0].plot(y, shear_p, "r", label="Shear+")
        axs[0].plot(y, shear_m, "b", label="Shear−")
        axs[0].set_title("Shear Envelope")
        axs[0].set_xlabel("Shear")
        axs[0].set_ylabel("y")
        axs[0].legend()

        # --- Bending ---
        axs[1].plot(y, bend_p, "r", label="Bending+")
        axs[1].plot(y, bend_m, "b", label="Bending−")
        axs[1].set_title("Bending Envelope")
        axs[1].set_xlabel("Bending")
        axs[1].legend()

        # --- Torsion ---
        axs[2].plot(y, tors_p, "r", label="Torsion+")
        axs[2].plot(y, tors_m, "b", label="Torsion−")
        axs[2].set_title("Torsion Envelope")
        axs[2].set_xlabel("Torsion")
        axs[2].legend()

    fig_stress.tight_layout()
    canvas_stress.draw_idle()

def load_airfoil_file():
    global airfoil_data, airfoil_filename

    filepath = filedialog.askopenfilename(
        title="Select Airfoil Coordinate File",
        filetypes=[
            ("Excel files", "*.xlsx *.xls"),
            ("CSV files", "*.csv")
        ]
    )

    if not filepath:
        return

    try:
        if filepath.endswith(".csv"):
            df = pd.read_csv(filepath)
        else:
            df = pd.read_excel(filepath)

        airfoil_data = df.to_numpy()
        airfoil_filename = os.path.basename(filepath)

        airfoil_label.config(text=f"Airfoil data selected: {airfoil_filename}")

        update_airfoil_plot()   # ✅ CALL AFTER DATA EXISTS

        messagebox.showinfo("Success", "Airfoil data loaded successfully!")

    except Exception as e:
        messagebox.showerror("Error", f"Failed to load airfoil data:\n{e}")



def load_stress_file():
    global stress_data, stress_filename

    filepath = filedialog.askopenfilename(
        title="Select Stress Data File",
        filetypes=[
            ("Excel files", "*.xlsx *.xls"),
            ("CSV files", "*.csv")
        ]
    )

    if not filepath:
        return

    try:
        if filepath.endswith(".csv"):
            df = pd.read_csv(filepath)
        else:
            df = pd.read_excel(filepath)

        stress_data = df.to_numpy()
        stress_filename = os.path.basename(filepath)

        stress_label.config(text=f"Stress data selected: {stress_filename}")
        messagebox.showinfo("Success", "Stress data loaded successfully!")

        update_stress_plot()    # ✅ CALL AFTER DATA EXISTS

    except Exception as e:
        messagebox.showerror("Error", f"Failed to load stress data:\n{e}")

def run_analysis():
    if airfoil_data is None or stress_data is None:
        messagebox.showwarning("Warning", "Please load both airfoil and stress data before analysis.")
        return

    try:
        result = analysis()
        messagebox.showinfo("Analysis Complete", f"Analysis result: {result}")
    except Exception as e:
        messagebox.showerror("Error", f"Analysis failed:\n{e}")

# ----------------------------
# GUI
# ----------------------------
if __name__ == "__main__":
    airfoil_data = None
    stress_data = None
    airfoil_filename = None
    stress_filename = None

    

    root = tk.Tk()
    root.title("Airfoil & Stress Data Loader")

    def open_link(event):
        webbrowser.open_new("http://airfoiltools.com/airfoil/naca4digit")

    # Link
    link_label = tk.Label(
        root,
        text="Get airfoil data from UIUC Airfoil Database",
        fg="blue",
        cursor="hand2"
    )
    link_label.pack(pady=(10, 5))
    link_label.bind("<Button-1>", open_link)


    # --- Plot_Inits ---

    fig, ax = plt.subplots(figsize=(4, 3))
    canvas = FigureCanvasTkAgg(fig, master=root)
    canvas.get_tk_widget().pack(pady=10)


    # --- Stress envelope plot ---
    fig_stress, axs = plt.subplots(1, 3, figsize=(9, 3))
    canvas_stress = FigureCanvasTkAgg(fig_stress, master=root)
    canvas_stress.get_tk_widget().pack(pady=10)

    # --- Sanity check plots ---
    update_airfoil_plot()
    update_stress_plot()

    # ---- Airfoil upload ----
    airfoil_btn = tk.Button(
        root,
        text="Upload Airfoil Data",
        width=30,
        command=load_airfoil_file
    )
    airfoil_btn.pack(pady=(10, 2))

    airfoil_label = tk.Label(
        root,
        text="Airfoil data selected: None"
    )
    airfoil_label.pack()

    # ---- Stress upload ----
    stress_btn = tk.Button(
        root,
        text="Upload Stress Data",
        width=30,
        command=load_stress_file
    )
    stress_btn.pack(pady=(15, 2))

    stress_label = tk.Label(
        root,
        text="Stress data selected: None"
    )
    stress_label.pack()

    analyze_btn = tk.Button(root, text="Analyze Data", width=30, command=run_analysis)
    analyze_btn.pack(pady=(20, 10))

    root.mainloop()
