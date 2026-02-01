from itertools import cycle              # Used to create an infinite loop over images
from PIL import Image, ImageTk           # Image = image processing, ImageTk = Tkinter support
import time                              # Used for delay between images
import tkinter as tk                     # GUI library

# Create the main Tkinter window
root = tk.Tk()
root.title("Image Slideshow")            # Set window title

# List of image file paths
image_paths = [
    "images1.jpg",
    "images2.jpg",
    "images3.jpg",
    "images4.jpg",
    "images5.jpg"
]

# Desired size for all images (width, height)
image_size = (1080, 1080)

# Open each image and resize it
images = [Image.open(path).resize(image_size) for path in image_paths]

# Convert PIL images to Tkinter-compatible images
# This step is necessary to display images in Tkinter
photo_images = [ImageTk.PhotoImage(image) for image in images]

# Label widget to display images
label = tk.Label(root)
label.pack()

# Function to update images one by one
def update_image():
    for photo_image in photo_images:
        label.config(image=photo_image)  # Change the image in the label
        label.update()                   # Force GUI to update immediately
        time.sleep(2)                    # Pause for 2 seconds before next image

# Create a cycle iterator (not used currently, but useful for infinite looping)
slideshow = cycle(photo_images)

# Function called when the button is clicked
def slideshow_start():
    # Runs the slideshow once
    for _ in range(len(image_paths)):
        update_image()

# Button to start the slideshow
play_slideshow = tk.Button(
    root,
    text='Play Slideshow',
    command=slideshow_start
)
play_slideshow.pack()

# Start the Tkinter event loop
root.mainloop()
