
import tkinter as tk
from tkinter import messagebox, filedialog
from PIL import Image, ImageTk
from pathlib import Path

# Store the currently loaded photograph
current_image = None


# Display information about SnowTrack
def show_about():
    messagebox.showinfo(
        "About SnowTrack",
        "SnowTrack\n"
        "Snow Depth Monitoring Application\n\n"
        "Designed to monitor snow accumulation "
        "using photographs from remote cameras in Alaska."
    )


# Resize and display the photograph
def display_image(event=None):
    if current_image is None:
        return

    width = image_frame.winfo_width() - 20
    height = image_frame.winfo_height() - 20

    if width < 1 or height < 1:
        return

    img = current_image.copy()
    img.thumbnail((width, height))

    photo = ImageTk.PhotoImage(img)

    image_label.configure(image=photo, text="")
    image_label.image = photo


# Select and open a photograph
def open_image():
    global current_image

    file_path = filedialog.askopenfilename(
        title="Select a Snow Monitoring Photograph",
        filetypes=[
            ("Image Files", "*.jpg *.jpeg *.png"),
            ("JPEG Files", "*.jpg *.jpeg"),
            ("PNG Files", "*.png"),
            ("All Files", "*.*")
        ]
    )

    if not file_path:
        return

    try:
        with Image.open(file_path) as img:
            current_image = img.copy()

        display_image()

        filename = Path(file_path).name

        status_label.configure(
            text=f"Status: Loaded {filename}"
        )

    except (OSError, ValueError) as error:
        messagebox.showerror(
            "Image Error",
            f"Unable to open the selected photograph.\n\n{error}"
        )


# Create the main application window
root = tk.Tk()
root.title("SnowTrack - Snow Depth Monitoring")
root.geometry("1000x750")
root.minsize(800, 600)
root.configure(bg="#e8eef4")

# Create the application header
header = tk.Frame(root, bg="#244766")
header.pack(fill="x")

title = tk.Label(
    header,
    text="SnowTrack",
    font=("Arial", 26, "bold"),
    bg="#244766",
    fg="white"
)
title.pack(pady=(12, 0))

subtitle = tk.Label(
    header,
    text="Snow Depth Monitoring Application",
    font=("Arial", 12),
    bg="#244766",
    fg="white"
)
subtitle.pack(pady=(0, 12))

# Create the toolbar
toolbar = tk.Frame(root, bg="#d4dfe9")
toolbar.pack(fill="x", padx=10, pady=10)

# Add the Open Image button
open_button = tk.Button(
    toolbar,
    text="Open Image",
    width=12,
    command=open_image
)
open_button.pack(side="left", padx=5, pady=5)

about_button = tk.Button(
    toolbar,
    text="About",
    width=12,
    command=show_about
)
about_button.pack(side="left", padx=5, pady=5)

exit_button = tk.Button(
    toolbar,
    text="Exit",
    width=12,
    command=root.destroy
)
exit_button.pack(side="right", padx=5, pady=5)

# Create the status bar
status_label = tk.Label(
    root,
    text="Status: Ready",
    anchor="w",
    bg="#244766",
    fg="white",
    padx=10,
    pady=6
)
status_label.pack(side="bottom", fill="x")

# Create the photograph display area
image_frame = tk.Frame(
    root,
    bg="white",
    relief="sunken",
    borderwidth=2
)
image_frame.pack(
    fill="both",
    expand=True,
    padx=10,
    pady=5
)

image_label = tk.Label(
    image_frame,
    text="No photograph loaded",
    font=("Arial", 16),
    bg="white",
    fg="#666666"
)
image_label.place(
    relx=0.5,
    rely=0.5,
    anchor="center"
)

# Adjust the photograph when the window is resized
image_frame.bind("<Configure>", display_image)

# Run the application
root.mainloop()
