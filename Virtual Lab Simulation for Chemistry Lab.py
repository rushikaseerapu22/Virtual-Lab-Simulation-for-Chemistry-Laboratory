# -----------------------------------------------
# Virtual Chemistry Lab Simulation Project
# Developed using Python (Tkinter + Matplotlib)
# -----------------------------------------------

import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
import numpy as np

# -------------- FUNCTIONS ----------------

def open_lab():
    home_frame.pack_forget()
    lab_frame.pack(fill="both", expand=True)

def back_home():
    lab_frame.pack_forget()
    home_frame.pack(fill="both", expand=True)

def run_simulation():
    experiment = exp_combo.get()

    if not experiment:
        messagebox.showwarning("No Experiment Selected", "Please select an experiment first.")
        return

    # Clear old theory
    theory_text.delete(1.0, tk.END)

    plt.figure(figsize=(7, 4))

    # 1️⃣ Reaction Rate vs Temperature
    if experiment == "Reaction Rate vs Temperature":
        temp = np.arange(20, 100, 10)
        rate = np.exp((temp - 20) / 20)
        plt.plot(temp, rate, marker='o', color='orange', linewidth=2)
        plt.title("Reaction Rate vs Temperature")
        plt.xlabel("Temperature (°C)")
        plt.ylabel("Reaction Rate (units)")
        plt.grid(True)
        theory = (
            "This experiment shows how reaction rate increases with temperature.\n"
            "As temperature rises, molecules move faster, increasing collisions and reaction speed."
        )

    # 2️⃣ Acid-Base Titration
    elif experiment == "Acid-Base Titration Simulation":
        vol = np.linspace(0, 25, 100)
        pH = 7 + 3 * np.tanh(vol - 12.5)
        plt.plot(vol, pH, 'b', linewidth=2)
        plt.axvline(12.5, color='r', linestyle='--', label='Equivalence Point')
        plt.title("Acid-Base Titration Curve")
        plt.xlabel("Volume of NaOH added (mL)")
        plt.ylabel("pH")
        plt.legend()
        plt.grid(True)
        theory = (
            "A titration determines the concentration of an unknown acid or base.\n"
            "At the equivalence point, the acid is completely neutralized by the base."
        )

    # 3️⃣ pH Neutralization Curve
    elif experiment == "pH Neutralization Curve":
        volume = np.linspace(0, 14, 100)
        pH = 7 - 3 * np.tanh(volume - 7)
        plt.plot(volume, pH, color="green", linewidth=2)
        plt.title("pH Neutralization Process")
        plt.xlabel("Base Volume (mL)")
        plt.ylabel("pH Level")
        plt.grid(True)
        theory = (
            "Neutralization occurs when an acid reacts with a base to form salt and water.\n"
            "The pH gradually moves toward 7 as neutralization progresses."
        )

    # 4️⃣ Concentration vs Absorbance (Beer-Lambert Law)
    elif experiment == "Concentration vs Absorbance (Beer-Lambert Law)":
        conc = np.linspace(0, 1, 10)
        absorb = 0.85 * conc
        plt.plot(conc, absorb, 'r-o', linewidth=2)
        plt.title("Beer-Lambert Law: Absorbance vs Concentration")
        plt.xlabel("Concentration (mol/L)")
        plt.ylabel("Absorbance")
        plt.grid(True)
        theory = (
            "According to the Beer-Lambert Law, absorbance is directly proportional\n"
            "to the concentration of the absorbing species."
        )

    # 5️⃣ Catalyst Effect on Reaction Rate
    elif experiment == "Catalyst Effect on Reaction Rate":
        time = np.linspace(0, 10, 100)
        no_cat = np.exp(-0.3 * time)
        with_cat = np.exp(-0.6 * time)
        plt.plot(time, no_cat, 'r--', label="Without Catalyst")
        plt.plot(time, with_cat, 'g-', label="With Catalyst")
        plt.title("Catalyst Effect on Reaction Rate")
        plt.xlabel("Time (s)")
        plt.ylabel("Reactant Concentration")
        plt.legend()
        plt.grid(True)
        theory = (
            "Catalysts speed up reactions by lowering activation energy.\n"
            "This simulation compares reactions with and without a catalyst."
        )

    # Display theory text
    theory_text.insert(tk.END, theory)
    plt.show()

# -------------- MAIN WINDOW ----------------

root = tk.Tk()
root.title("Virtual Chemistry Lab Simulation")
root.geometry("900x600")
root.config(bg="#1a103d")

# -------------- HOME PAGE ----------------
home_frame = tk.Frame(root, bg="#1a103d")
home_frame.pack(fill="both", expand=True)

title = tk.Label(
    home_frame,
    text="🧪 Virtual Chemistry Laboratory Simulation 🧪",
    font=("Times New Roman", 24, "bold"),
    bg="#1a103d",
    fg="#f0b429"
)
title.pack(pady=60)

desc = tk.Label(
    home_frame,
    text=("An innovative educational tool that simulates chemistry experiments "
          "in a safe and digital environment.\n"
          "Experience reactions, visualize data, and learn interactively!"),
    font=("Arial", 14),
    bg="#1a103d",
    fg="white",
    wraplength=700,
    justify="center"
)
desc.pack(pady=20)

start_btn = tk.Button(
    home_frame,
    text="Start Experiment ▶",
    font=("Arial", 16, "bold"),
    bg="#f0b429",
    fg="black",
    padx=30,
    pady=10,
    relief="raised",
    command=open_lab
)
start_btn.pack(pady=40)

footer = tk.Label(
    home_frame,
    text="Developed using Python | Virtual Lab Project",
    font=("Arial", 10),
    bg="#1a103d",
    fg="white"
)
footer.pack(side="bottom", pady=10)

# -------------- LAB PAGE ----------------
lab_frame = tk.Frame(root, bg="#2c1a4d")

lab_title = tk.Label(
    lab_frame,
    text="Chemistry Experiment Simulation Lab",
    font=("Times New Roman", 20, "bold"),
    fg="white",
    bg="#2c1a4d"
)
lab_title.pack(pady=20)

exp_label = tk.Label(
    lab_frame,
    text="Select an Experiment:",
    font=("Arial", 14),
    bg="#2c1a4d",
    fg="white"
)
exp_label.pack(pady=10)

experiments = [
    "Reaction Rate vs Temperature",
    "Acid-Base Titration Simulation",
    "pH Neutralization Curve",
    "Concentration vs Absorbance (Beer-Lambert Law)",
    "Catalyst Effect on Reaction Rate"
]

exp_combo = ttk.Combobox(lab_frame, values=experiments, font=("Arial", 12), state="readonly", width=50)
exp_combo.pack(pady=5)
exp_combo.current(0)

simulate_btn = tk.Button(
    lab_frame,
    text="Run Simulation ▶",
    font=("Arial", 14, "bold"),
    bg="#f0b429",
    fg="black",
    relief="raised",
    bd=4,
    width=18,
    command=run_simulation
)
simulate_btn.pack(pady=20)

theory_label = tk.Label(
    lab_frame,
    text="📘 Experiment Theory:",
    font=("Arial", 14, "bold"),
    bg="#2c1a4d",
    fg="white"
)
theory_label.pack(pady=5)

theory_text = tk.Text(lab_frame, width=80, height=6, wrap="word", font=("Arial", 12))
theory_text.pack(pady=5)

back_btn = tk.Button(
    lab_frame,
    text="⬅ Back to Home",
    font=("Arial", 12, "bold"),
    bg="#f0b429",
    fg="black",
    command=back_home
)
back_btn.pack(pady=20)

# -------------- RUN APP ----------------
root.mainloop()
