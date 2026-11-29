
import tkinter as tk
from tkinter import messagebox, filedialog
from PIL import Image, ImageTk
from pathlib import Path

# Store the currently loaded photograph and image collection
current_image = None
image_files = []
current_index = 0

# Supported image file extensions
supported_extensions = (".jpg", ".jpeg", ".png")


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


# Update the image counter and navigation buttons
def update_navigation():
    total = len(image_files)

    if total == 0:
        counter_label.configure(text="Image 0 of 0")
    else:
        counter_label.configure(
            text=f"Image {current_index + 1} of {total}"
        )

    previous_button.configure(
        state="normal" if current_index > 0 else "disabled"
    )

    next_button.configure(
        state="normal"
        if current_index < total - 1
        else "disabled"
    )


# Load a photograph and update the display
def load_image(file_path):
    global current_image

    try:
        with Image.open(file_path) as img:
            new_image = img.copy()

        current_image = new_image

        display_image()

        filename = Path(file_path).name

        status_label.configure(
            text=f"Status: Loaded {filename}"
        )

        return True

    except (OSError, ValueError) as error:
        messagebox.showerror(
            "Image Error",
            f"Unable to open the selected photograph.\n\n{error}"
        )

        return False


# Select and open an individual photograph
def open_image():
    global image_files, current_index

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

    if load_image(file_path):
        image_files = [Path(file_path)]
        current_index = 0
        update_navigation()


# Select a folder containing photographs
def open_folder():
    global image_files, current_index

    folder_path = filedialog.askdirectory(
        title="Select a Snow Monitoring Image Folder"
    )

    if not folder_path:
        return

    try:
        files = sorted(
            [
                file
                for file in Path(folder_path).iterdir()
                if file.is_file()
                and file.suffix.lower() in supported_extensions
            ],
            key=lambda file: file.name.lower()
        )

    except OSError as error:
        messagebox.showerror(
            "Folder Error",
            f"Unable to access the selected folder.\n\n{error}"
        )
        return

    if not files:
        messagebox.showwarning(
            "No Photographs",
            "The selected folder does not contain "
            "any supported image files."
        )
        return

    if load_image(files[0]):
        image_files = files
        current_index = 0
        update_navigation()


# Display the previous photograph
def previous_image():
    global current_index

    if current_index > 0:
        new_index = current_index - 1

        if load_image(image_files[new_index]):
            current_index = new_index
            update_navigation()


# Display the next photograph
def next_image():
    global current_index

    if current_index < len(image_files) - 1:
        new_index = current_index + 1

        if load_image(image_files[new_index]):
            current_index = new_index
            update_navigation()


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

# Open individual photograph button
open_button = tk.Button(
    toolbar,
    text="Open Image",
    width=12,
    command=open_image
)
open_button.pack(side="left", padx=5, pady=5)

# Open photograph folder button
folder_button = tk.Button(
    toolbar,
    text="Open Folder",
    width=12,
    command=open_folder
)
folder_button.pack(side="left", padx=5, pady=5)

# Previous photograph button
previous_button = tk.Button(
    toolbar,
    text="Previous",
    width=10,
    command=previous_image,
    state="disabled"
)
previous_button.pack(side="left", padx=5, pady=5)

# Next photograph button
next_button = tk.Button(
    toolbar,
    text="Next",
    width=10,
    command=next_image,
    state="disabled"
)
next_button.pack(side="left", padx=5, pady=5)

# About button
about_button = tk.Button(
    toolbar,
    text="About",
    width=10,
    command=show_about
)
about_button.pack(side="left", padx=5, pady=5)

# Exit button
exit_button = tk.Button(
    toolbar,
    text="Exit",
    width=10,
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

# Create the image counter
counter_label = tk.Label(
    root,
    text="Image 0 of 0",
    font=("Arial", 11, "bold"),
    bg="#e8eef4",
    fg="#244766"
)
counter_label.pack(side="bottom", pady=5)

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

# Initialize navigation controls
update_navigation()

# Run the application
root.mainloop()
