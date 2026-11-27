#-----------------------------------------------------------------------------
# Name:        Tkinter Demo (tkinter_demo.py)
# Purpose:     Demonstrating a basic Tkinter window with a Label, Entry,
#              Button and event-driven function that converts Celsius to
#              Fahrenheit
#
# Author:      Mr. Kowalczewski
# Created:     28-Sept-2026
# Updated:     28-Sept-2026
#-----------------------------------------------------------------------------

# import at the top of your program (but below the header)
# 'as tk' lets us type 'tk' instead of 'tkinter' every time
import tkinter as tk


def calculate_fahrenheit():
    # gets data from celsius_entry box, performs conversion
    celsius_val = float(celsius_entry.get())

    # this calculation could be in a separate function (with parameters and a return)
    # to show understanding of other concepts
    fahrenheit_val = (celsius_val * 9/5) + 32

    # changes result_label
    result_label.config(text=f"{fahrenheit_val:.1f} degrees Fahrenheit")


# creates the main window (called root in this case)
root = tk.Tk()

# when you create items, they are not placed in the window until later!
# create a 'Label' in the root window
instruction_label = tk.Label(root, text="Enter temperature in Celsius:")

# create an 'Entry' (text) box
celsius_entry = tk.Entry(root)

# create a button. 'command' calls the function calculate_fahrenheit
convert_button = tk.Button(root, text="Convert", command=calculate_fahrenheit)

# create a label for the result
result_label = tk.Label(root, text="Result will show here")

# lay out all of the items. .pack() stacks them on top of each other.
# pady adds padding (spacing) on the y-axis
instruction_label.pack(pady=5)
celsius_entry.pack(pady=5)
convert_button.pack(pady=10)
result_label.pack(pady=5)

# start the application. The program WAITS HERE until an event happens (a button press, for example)
root.mainloop()
