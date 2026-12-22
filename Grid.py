import math

import numpy as np
import matplotlib.pyplot as plt

import tkinter as tk
from tkinter import ttk

# VARS
global grid
data = ""
ecc_level = 0

CAPACITIES = {
    "Low (7%)": [17, 32, 53, 78, 106, 134, 154, 192, 230, 271, 321, 367, 425, 458, 520, 586, 644, 718, 792, 858, 929, 1003, 1091, 1171, 1273, 1367, 1465, 1528, 1628, 1732, 1840, 1952, 2068, 2188, 2303, 2431, 2563, 2699, 2809, 2953],
    "Medium (15%)": [14, 26, 42, 62, 84, 106, 122, 152, 180, 213, 251, 287, 331, 362, 412, 450, 504, 560, 624, 666, 711, 779, 857, 911, 997, 1059, 1125, 1190, 1264, 1370, 1452, 1538, 1628, 1722, 1809, 1911, 1989, 2099, 2213, 2331],
    "Quality (25%)": [11, 20, 32, 46, 60, 74, 86, 108, 130, 151, 177, 203, 241, 258, 292, 322, 364, 394, 442, 482, 509, 565, 611, 661, 715, 751, 805, 868, 908, 982, 1030, 1112, 1168, 1228, 1283, 1351, 1423, 1499, 1579, 1663],
    "High (30%)": [7, 14, 24, 34, 44, 58, 64, 84, 98, 119, 137, 155, 177, 194, 220, 250, 280, 310, 338, 382, 403, 439, 461, 511, 535, 593, 625, 658, 698, 742, 790, 842, 898, 958, 983, 1051, 1093, 1139, 1219, 1273],
}

# FUNCS

def checks():
    data_check = data_box.get()
    ecc_level_check = ecc_box.get()
    
    # Data checks
    if data_check == "" or data_check == "Enter QR Code data here...":
        error_label.config(text="Error: Please enter valid QR Code data.")
        return
    elif len(data_check) < 8:
        error_label.config(text="Error: Data must be at least 8 characters long.")
        return
    
    # Length checks
    if ecc_level_check == "Low (7%)":
        if len(data_check) > 2953:
            error_label.config(text="Error: Data exceeds maximum length for Low ECC Level (2,953 characters).")
            return
    if ecc_level_check == "Medium (15%)":
        if len(data_check) > 2331:
            error_label.config(text="Error: Data exceeds maximum length for Medium ECC Level (2,331 characters).")
            return
    if ecc_level_check == "Quality (25%)":
        if len(data_check) > 1663:
            error_label.config(text="Error: Data exceeds maximum length for Quality ECC Level (1,663 characters).")
            return
    if ecc_level_check == "High (30%)":
        if len(data_check) > 1273:
            error_label.config(text="Error: Data exceeds maximum length for High ECC Level (1,273 characters).")
            return

    global data, ecc_level
    data = data_check
    ecc_level = ecc_level_check

    root.destroy()

def calculate_size():
    global ecc_level

    for size_test in range(0, 40):
        capacity_test = CAPACITIES[ecc_level][size_test]

        if capacity_test > len(data):
            size = size_test * 4 + 21
            return size

def generate():
    global grid
    size = calculate_size()
    grid = np.full((size, size), 0.5)

    # Reserved Areas

    grid[:9, :9] = 0
    grid[-8:, :9] = 0
    grid[:9, -8:] = 0

    grid[-8, 8] = 1 # Dark Module

    # Position Detection Patterns

    grid[:8, :8] = 0 # Top Left
    grid[:7, :7] = 1
    grid[1:6, 1:6] = 0
    grid[2:5, 2:5] = 1

    grid[-8:, :8] = 0 # Bottom Left
    grid[-7:, :7] = 1
    grid[-6:-1, 1:6] = 0
    grid[-5:-2, 2:5] = 1

    grid[:8, -8:] = 0 # Top Right
    grid[:7, -7:] = 1
    grid[1:6, -6:-1] = 0
    grid[2:5, -5:-2] = 1

    # Timing Patterns

    on = True
    for module in range(8, size - 8): # Collumn
        grid[module, 6] = on
        on = not on
    
    on = True
    for module in range(8, size - 8): # Row
        grid[6, module] = on
        on = not on
    
    # Alignment Patterns

    version = (size - 21) // 4 + 1
    gaps = (version // 7) + 1
    spacing = math.ceil(((size - 13) / gaps) / 2) * 2

    positions = [6, size - 7]

    for gap in range(1, gaps):
        positions.append((size - 7) - (gap * spacing))
    
    for i in range(len(positions)):
        for j in range(len(positions)):
            x = positions[i]
            y = positions[j]
            
            if not (x == 6 and y == 6) and not (x == size - 7 and y == 6) and not (x == 6 and y == size - 7):
                grid[x-2:x+3, y-2:y+3] = 1
                grid[x-1:x+2, y-1:y+2] = 0
                grid[x, y] = 1

    print(size)
    return grid



# MENU WINDOW

root = tk.Tk()
root.title("Generation Settings Menu")
root.geometry("320x250")
root.minsize(200, 130)
root.maxsize(320, 250)

# TTK Widgets
ecc_label = ttk.Label(root, text="Error Correction Level:", font=("Arial", 10))
ecc_label.pack(pady=(12, 4))

ecc_box = ttk.Combobox(root, values=["Low (7%)", "Medium (15%)", "Quality (25%)", "High (30%)"], state="readonly")
ecc_box.current(1)
ecc_box.pack(pady=(0, 14))

data_box = ttk.Entry(root, width=22)
data_box.insert(0, "Enter QR Code data here...")
data_box.pack(pady=(0, 8))

error_label = ttk.Label(root, text="", font=("Arial", 10), foreground="red", wraplength=280)
error_label.pack(pady=(0, 4))

enter_button = ttk.Button(root, text="Generate", command=checks)
enter_button.pack()

root.mainloop()



# CODE WINDOW

generate()

plt.figure("QR Code", facecolor="xkcd:dark teal")
plt.imshow(grid, cmap="Greys", vmin=0, vmax=1, interpolation="nearest")
plt.axis("off")
plt.show()