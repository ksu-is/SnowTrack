
import tkinter as tk
from tkinter import messagebox

# Display information about SnowTrack
def show_about():
    messagebox.showinfo(
        "About SnowTrack",
        "SnowTrack\n"
        "Snow Depth Monitoring Application\n\n"
        "Designed to monitor snow accumulation "
        "using photographs from remote cameras in Alaska."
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
image_label.pack(expand=True)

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

# Run the application
root.mainloop()
