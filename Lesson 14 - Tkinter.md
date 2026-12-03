# Lesson 14 - Tkinter

The example code for this lesson is in `tkinter_demo.py`. (It is not called `tkinter.py`: a file with
that name would be imported instead of the real module.)

One of the criteria on the upcoming assignment is:

> I can work independently, using support documentation, to design and write
> functioning computer programs.

That means you will learn something new on your own and use it in your
program. Learn from sources such as tutorials (websites or videos) or official
reference pages (https://docs.python.org/3/reference/index.html), not from AI
tools.

## Modules

Last lesson you explored modules on your own using documentation and
tutorials. Tkinter is another module that comes with Python. This lesson will explain some basics - if you want to use this on your upcoming assignment, it will be up to you to explore it further and use something new within it.

## Tkinter

Tkinter comes with Python. It lets us build a graphical window instead of
relying on `input()`.

```python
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
```

**Note:** Tkinter works differently from our earlier console programs. Before,
our code ran from top to bottom and paused completely at each `input()` to wait
for us. This is called **sequential programming**.

A sequential program:

1. Runs top to bottom.
2. Reaches an `input()` and stops completely.
3. Gets input from the user.
4. Passes those values as parameters to a function.
5. Gets a return value and prints it.
6. Carries on and then finishes (closes).

Tkinter uses **event-driven programming**:

1. All the code runs instantly from top to bottom, setting up the window
   (Labels, Entry boxes, Buttons).
2. The code reaches `root.mainloop()`. Setup is done, and the program waits,
   keeping the window open and listening.
3. Tkinter waits for an event (such as the user clicking a button).
4. The event runs the button's `command` function.
5. Inside that function, the program finally reads the input from the Entry
   boxes with `.get()`.
6. The function processes the data and updates the window (changing a Label).
7. When the function finishes, the program does not close. It goes back to
   step 2 and waits at `mainloop()` for the next click.

Input cannot be collected in the main code, because that all runs instantly
when the program first opens. That is why we collect input inside a function
that runs when an event happens.

## What this means for you

Your next assignment must show that you can `raise` exceptions in functions and use `try` and `except` to catch errors. If you choose
Tkinter:

- write a function (triggered by a button or other event) that only **collects the inputs**
- have that function call another function (with `try` and `except`) of the kind we are used to:parameters in, a return value out, raising errors when the parameters are bad

For example:

```python
def calculate_fahrenheit_button():
       
    try:
        # gets data from celsius_entry box (this could crash!)
        celsius_val = float(celsius_entry.get())
        # call a regular function to receive the message
        message = calculate_fahrenheit(celsius_val)
    except Exception as e:
        message = f"Error has occured: {e}"
    
    # changes result_label
    result_label.config(text=f"{message} degrees Fahrenheit")


def calculate_fahrenheit(celsius_val):

    # checking celsius_val for type and value
    if not isinstance(celsius_val, float):
        raise TypeError("Temperature must be a float")
    if celsius_val < 1000:
        raise ValueError("Can't go below 1000")
    
    # calculate and return the fahrenheit value
    fahrenheit_val = (celsius_val * 9/5) + 32
    return fahrenheit_val
   
```

Think of it this way: in Tkinter the "main code" exists within the "event" functions.  We still want to have regular functions outside of those like we've had in the past (re-usable, safe etc).

## Lab

That is it for the lesson. Move on to Lab 14, in `README.md`.
