import os
import sys
import tkinter as tk

# Папка, де лежить цей файл (корінь проєкту)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Кажемо Python шукати файли ще й у front-end
sys.path.append(os.path.join(BASE_DIR, "front-end"))

from gui import TrisGUI


if __name__ == "__main__":
    root = tk.Tk()
    TrisGUI(root)
    root.mainloop()
