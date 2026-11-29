
import tkinter as tk
from tkinter import messagebox, filedialog
from PIL import Image, ImageTk
from pathlib import Path
from datetime import datetime
import math
import csv
import os
import shutil

# Store the currently loaded photograph and image collection
current_image = None
current_file = None
image_files = []
current_index = 0

# Store recorded snow depth measurements
measurements = {}

# Supported image file extensions
supported_extensions = (".jpg", ".jpeg", ".png")

# Permanent data storage location
data_folder = Path.home() / "Documents" / "SnowTrack_Data"
csv_file = data_folder / "snow_measurements.csv"

# CSV column names
csv_fields = [
    "site",
    "date",
    "time",
    "filename",
    "snow_depth_cm",
    "image_path"
]


# Save all recorded measurements to CSV
def save_measurements(records):
    temporary_file = csv_file.with_suffix(".tmp")

    try:
        data_folder.mkdir(parents=True, exist_ok=True)

        sorted_records = sorted(
            records.values(),
            key=lambda record: (
                record["site"].lower(),
                record["date"],
                record["time"],
                record["filename"]
            )
        )

        with temporary_file.open(
            "w",
            newline="",
            encoding="utf-8-sig"
        ) as file:

            writer = csv.DictWriter(
                file,
                fieldnames=csv_fields
            )

            writer.writeheader()
            writer.writerows(sorted_records)

        # Replace the original file only after writing succeeds
        temporary_file.replace(csv_file)

        return True

    except (OSError, ValueError, csv.Error) as error:
        messagebox.showerror(
            "Save Error",
            "Unable to save measurements.\n\n"
            "If the CSV file is open in Excel, "
            "close it and try again.\n\n"
            f"{error}"
        )

        return False


# Load previously saved measurements
def load_measurements():
    global measurements

    try:
        data_folder.mkdir(parents=True, exist_ok=True)

        if not csv_file.exists():
            return save_measurements({})

        loaded_records = {}

        with csv_file.open(
            "r",
            newline="",
            encoding="utf-8-sig"
        ) as file:

            reader = csv.DictReader(file)

            if not set(csv_fields).issubset(
                reader.fieldnames or []
            ):
                raise ValueError(
                    "The CSV file is missing required columns."
                )

            for row in reader:
                if not row["image_path"]:
                    raise ValueError("Missing image path.")

                image_path = Path(
                    row["image_path"]
                ).resolve()

                depth = float(row["snow_depth_cm"])

                if not math.isfinite(depth) or depth < 0:
                    raise ValueError(
                        "Invalid saved snow depth."
                    )

                datetime.strptime(
                    row["date"], "%Y-%m-%d"
                )

                datetime.strptime(
                    row["time"], "%H:%M:%S"
                )

                loaded_records[image_path] = {
                    "site": row["site"],
                    "date": row["date"],
                    "time": row["time"],
                    "filename": row["filename"],
                    "snow_depth_cm": depth,
                    "image_path": str(image_path)
                }

        measurements = loaded_records

        return True

    except (
        OSError,
        ValueError,
        TypeError,
        KeyError,
        csv.Error
    ) as error:

        messagebox.showerror(
            "Data Loading Error",
            "Unable to load saved measurements.\n\n"
            "Recording has been disabled to protect "
            "the existing data file.\n\n"
            f"{error}"
        )

        return False


# Export measurements to a separate CSV file
def export_csv():
    if not storage_ready:
        messagebox.showwarning(
            "Data Unavailable",
            "The measurement data could not be loaded."
        )
        return

    if not measurements:
        messagebox.showwarning(
            "No Measurements",
            "There are no recorded measurements to export."
        )
        return

    export_path = filedialog.asksaveasfilename(
        title="Export SnowTrack Measurements",
        initialdir=str(data_folder),
        initialfile="SnowTrack_Export.csv",
        defaultextension=".csv",
        filetypes=[("CSV Files", "*.csv")]
    )

    if not export_path:
        return

    try:
        destination = Path(export_path).resolve()

        if destination == csv_file.resolve():
            messagebox.showwarning(
                "Export Location",
                "Please select a different filename "
                "from the main measurement data file."
            )
            return

        shutil.copyfile(csv_file, destination)

        status_label.configure(
            text=f"Status: Exported {destination.name}"
        )

        messagebox.showinfo(
            "Export Complete",
            "Measurements successfully exported to:\n\n"
            f"{destination}"
        )

    except OSError as error:
        messagebox.showerror(
            "Export Error",
            f"Unable to export measurements.\n\n{error}"
        )


# Open the folder containing the measurement CSV
def open_data_folder():
    try:
        data_folder.mkdir(parents=True, exist_ok=True)
        os.startfile(str(data_folder))

    except OSError as error:
        messagebox.showerror(
            "Folder Error",
            f"Unable to open the data folder.\n\n{error}"
        )


# Display information about SnowTrack
def show_about():
    messagebox.showinfo(
        "About SnowTrack",
        "SnowTrack\n"
        "Snow Depth Monitoring Application\n\n"
        "Designed to monitor snow accumulation "
        "using photographs from remote cameras in Alaska.\n\n"
        f"Data file:\n{csv_file}"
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


# Update the measurement counter
def update_measurement_count():
    measurement_count_label.configure(
        text=f"Recorded measurements: {len(measurements)}"
    )


# Display previously recorded measurements for an image
def restore_measurement():
    date_var.set("")
    time_var.set("")
    depth_var.set("")

    if current_file in measurements:
        record = measurements[current_file]

        site_var.set(record["site"])
        date_var.set(record["date"])
        time_var.set(record["time"])
        depth_var.set(str(record["snow_depth_cm"]))


# Record and permanently save a snow depth measurement
def record_measurement():
    global measurements

    if not storage_ready:
        messagebox.showerror(
            "Storage Unavailable",
            "Measurements cannot be saved because "
            "the data file could not be loaded."
        )
        return

    if current_file is None:
        messagebox.showwarning(
            "No Photograph",
            "Please load a photograph before recording "
            "a snow depth measurement."
        )
        return

    site = site_var.get().strip()
    observation_date = date_var.get().strip()
    observation_time = time_var.get().strip()
    depth_text = depth_var.get().strip()

    if not site:
        messagebox.showwarning(
            "Missing Site",
            "Please enter the monitoring site name."
        )
        return

    # Validate the observation date
    try:
        parsed_date = datetime.strptime(
            observation_date,
            "%Y-%m-%d"
        )

        if parsed_date.strftime("%Y-%m-%d") != observation_date:
            raise ValueError

    except ValueError:
        messagebox.showerror(
            "Invalid Date",
            "Enter the observation date using YYYY-MM-DD."
        )
        return

    # Validate the observation time
    try:
        parsed_time = datetime.strptime(
            observation_time,
            "%H:%M:%S"
        )

        if parsed_time.strftime("%H:%M:%S") != observation_time:
            raise ValueError

    except ValueError:
        messagebox.showerror(
            "Invalid Time",
            "Enter the observation time using HH:MM:SS."
        )
        return

    # Validate the snow depth measurement
    try:
        snow_depth = float(depth_text)

        if not math.isfinite(snow_depth) or snow_depth < 0:
            raise ValueError

    except ValueError:
        messagebox.showerror(
            "Invalid Snow Depth",
            "Enter a valid snow depth of zero or greater "
            "in centimeters."
        )
        return

    # Prepare the updated measurement collection
    updated_measurements = measurements.copy()

    updated_measurements[current_file] = {
        "site": site,
        "date": observation_date,
        "time": observation_time,
        "filename": current_file.name,
        "snow_depth_cm": snow_depth,
        "image_path": str(current_file)
    }

    # Update memory only after the CSV saves successfully
    if not save_measurements(updated_measurements):
        return

    measurements = updated_measurements

    update_measurement_count()

    status_label.configure(
        text=f"Status: Saved {snow_depth:g} cm "
             f"for {current_file.name}"
    )

    messagebox.showinfo(
        "Measurement Saved",
        f"Site: {site}\n"
        f"Date: {observation_date}\n"
        f"Time: {observation_time}\n"
        f"Snow depth: {snow_depth:g} cm\n\n"
        "Measurement permanently saved to CSV."
    )


# Load a photograph and update the display
def load_image(file_path):
    global current_image, current_file

    try:
        with Image.open(file_path) as img:
            new_image = img.copy()

        current_image = new_image
        current_file = Path(file_path).resolve()

        display_image()
        restore_measurement()

        record_button.configure(
            state="normal" if storage_ready else "disabled"
        )

        status_label.configure(
            text=f"Status: Loaded {current_file.name}"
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


# Close the application
def exit_application():
    root.destroy()


# Create the main application window
root = tk.Tk()
root.title("SnowTrack - Snow Depth Monitoring")
root.geometry("1200x850")
root.minsize(1000, 650)
root.configure(bg="#e8eef4")

root.protocol("WM_DELETE_WINDOW", exit_application)

# Measurement input variables
site_var = tk.StringVar()
date_var = tk.StringVar()
time_var = tk.StringVar()
depth_var = tk.StringVar()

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

# Export CSV button
export_button = tk.Button(
    toolbar,
    text="Export CSV",
    width=12,
    command=export_csv
)
export_button.pack(side="left", padx=5, pady=5)

# Open data folder button
data_button = tk.Button(
    toolbar,
    text="Open Data Folder",
    width=16,
    command=open_data_folder
)
data_button.pack(side="left", padx=5, pady=5)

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
    command=exit_application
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

# Create the measurement panel
measurement_frame = tk.LabelFrame(
    root,
    text="Snow Depth Measurement",
    font=("Arial", 11, "bold"),
    bg="#d4dfe9",
    fg="#244766",
    padx=10,
    pady=10
)
measurement_frame.pack(
    side="bottom",
    fill="x",
    padx=10,
    pady=5
)

# Monitoring site input
tk.Label(
    measurement_frame,
    text="Monitoring Site",
    bg="#d4dfe9"
).grid(row=0, column=0, sticky="w", padx=5)

site_entry = tk.Entry(
    measurement_frame,
    textvariable=site_var,
    width=15
)
site_entry.grid(
    row=1, column=0,
    padx=5, pady=5, sticky="ew"
)

# Observation date input
tk.Label(
    measurement_frame,
    text="Date (YYYY-MM-DD)",
    bg="#d4dfe9"
).grid(row=0, column=1, sticky="w", padx=5)

date_entry = tk.Entry(
    measurement_frame,
    textvariable=date_var,
    width=16
)
date_entry.grid(
    row=1, column=1,
    padx=5, pady=5, sticky="ew"
)

# Observation time input
tk.Label(
    measurement_frame,
    text="Time (HH:MM:SS)",
    bg="#d4dfe9"
).grid(row=0, column=2, sticky="w", padx=5)

time_entry = tk.Entry(
    measurement_frame,
    textvariable=time_var,
    width=15
)
time_entry.grid(
    row=1, column=2,
    padx=5, pady=5, sticky="ew"
)

# Snow depth input
tk.Label(
    measurement_frame,
    text="Snow Depth (cm)",
    bg="#d4dfe9"
).grid(row=0, column=3, sticky="w", padx=5)

depth_entry = tk.Entry(
    measurement_frame,
    textvariable=depth_var,
    width=15
)
depth_entry.grid(
    row=1, column=3,
    padx=5, pady=5, sticky="ew"
)

# Record measurement button
record_button = tk.Button(
    measurement_frame,
    text="Record Measurement",
    command=record_measurement,
    bg="#244766",
    fg="white",
    state="disabled"
)
record_button.grid(
    row=1, column=4,
    padx=10, pady=5
)

# Recorded measurement counter
measurement_count_label = tk.Label(
    measurement_frame,
    text="Recorded measurements: 0",
    font=("Arial", 10, "bold"),
    bg="#d4dfe9",
    fg="#244766"
)
measurement_count_label.grid(
    row=2,
    column=0,
    columnspan=5,
    sticky="w",
    padx=5,
    pady=(5, 0)
)

# Display the permanent data file location
data_location_label = tk.Label(
    measurement_frame,
    text=f"Data file: {csv_file}",
    font=("Arial", 9),
    bg="#d4dfe9",
    fg="#244766",
    anchor="w"
)
data_location_label.grid(
    row=3,
    column=0,
    columnspan=5,
    sticky="w",
    padx=5,
    pady=(5, 0)
)

# Allow input fields to expand with the window
for column in range(4):
    measurement_frame.columnconfigure(column, weight=1)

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

# Load saved measurements when SnowTrack starts
storage_ready = load_measurements()

# Initialize application controls
update_navigation()
update_measurement_count()

if storage_ready:
    status_label.configure(
        text=f"Status: Ready - {len(measurements)} "
             "saved measurements loaded"
    )
else:
    status_label.configure(
        text="Status: Data storage unavailable"
    )

# Run the application
root.mainloop()
