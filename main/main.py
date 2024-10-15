import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk


def resize_image(event):
    global new_image  # To keep a reference to avoid garbage collection

    # Get the new dimensions of the window
    new_width = event.width
    new_height = event.height

    # Avoid running this code if the window size hasn't changed
    if new_width == resize_image.last_width and new_height == resize_image.last_height:
        return
    resize_image.last_width, resize_image.last_height = new_width, new_height

    # Resize the image to fit the window dimensions (stretching it)
    resized = original_image.resize((new_width, new_height), Image.Resampling.LANCZOS)
    new_image = ImageTk.PhotoImage(resized)

    # Update the image on the label
    background_image.config(image=new_image)
    background_image.image = new_image  # Keep a reference to avoid garbage collection


# Initialize the resize_image attributes to store last window dimensions
resize_image.last_width = 0
resize_image.last_height = 0

# Load the image using PIL
original_image = Image.open("./Images/start_screen.jpg")

# Set up the main window
start_screen = tk.Tk()
start_screen.title("Press a button to start")
start_screen.geometry("600x600")

# Create a label to display the image
background_image = ttk.Label(start_screen)
background_image.pack(fill="both", expand=True)

# Bind the resize event to the function
start_screen.bind("<Configure>", resize_image)

# Start the Tkinter event loop
start_screen.mainloop()