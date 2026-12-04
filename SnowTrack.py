
import tkinter as tk
from tkinter import messagebox, filedialog, ttk
from PIL import Image, ImageTk
from pathlib import Path
from datetime import datetime
import math
import csv
import os
import shutil

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import (
    FigureCanvasTkAgg,
    NavigationToolbar2Tk
)
import matplotlib.dates as mdates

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


# Display snow depth measurements graphically
def view_graph():

    if not storage_ready:
        messagebox.showwarning(
            "Data Unavailable",
            "The measurement data could not be loaded."
        )
        return

    if not measurements:
        messagebox.showwarning(
            "No Measurements",
            "Record at least one snow depth measurement "
            "before creating a graph."
        )
        return

    # Create a list of available monitoring sites
    sites = sorted(
        {
            record["site"]
            for record in measurements.values()
        },
        key=str.lower
    )

    # Create a separate graph window
    graph_window = tk.Toplevel(root)
    graph_window.title("SnowTrack - Snow Depth Graph")
    graph_window.geometry("1000x700")
    graph_window.minsize(700, 500)
    graph_window.configure(bg="#e8eef4")

    # Graph window header
    graph_header = tk.Frame(
        graph_window,
        bg="#244766"
    )
    graph_header.pack(fill="x")

    tk.Label(
        graph_header,
        text="SnowTrack - Snow Depth Over Time",
        font=("Arial", 20, "bold"),
        bg="#244766",
        fg="white"
    ).pack(pady=12)

    # Monitoring site selection controls
    graph_controls = tk.Frame(
        graph_window,
        bg="#d4dfe9"
    )
    graph_controls.pack(
        fill="x",
        padx=10,
        pady=10
    )

    tk.Label(
        graph_controls,
        text="Monitoring Site:",
        bg="#d4dfe9",
        font=("Arial", 11, "bold")
    ).pack(side="left", padx=10)

    selected_site = tk.StringVar(
        master=graph_window,
        value=sites[0]
    )

    site_dropdown = ttk.Combobox(
        graph_controls,
        textvariable=selected_site,
        values=sites,
        state="readonly",
        width=25
    )
    site_dropdown.pack(
        side="left",
        padx=5,
        pady=8
    )

    # Create a Matplotlib figure
    figure = Figure(
        figsize=(9, 5),
        dpi=100,
        facecolor="white"
    )

    axis = figure.add_subplot(111)

    # Create the graph statistics panel
    statistics_frame = tk.Frame(
        graph_window,
        bg="#d4dfe9"
    )
    statistics_frame.pack(
        side="bottom",
        fill="x",
        padx=10,
        pady=10
    )

    statistics_label = tk.Label(
        statistics_frame,
        text="",
        font=("Arial", 11, "bold"),
        bg="#d4dfe9",
        fg="#244766",
        justify="center"
    )
    statistics_label.pack(pady=10)

    # Create the graph display area
    graph_frame = tk.Frame(
        graph_window,
        bg="white"
    )
    graph_frame.pack(
        fill="both",
        expand=True,
        padx=10,
        pady=5
    )

    # Embed the Matplotlib graph in Tkinter
    canvas = FigureCanvasTkAgg(
        figure,
        master=graph_frame
    )

    # Add zoom, pan, and save controls
    graph_toolbar = NavigationToolbar2Tk(
        canvas,
        graph_frame,
        pack_toolbar=False
    )
    graph_toolbar.update()
    graph_toolbar.pack(
        side="bottom",
        fill="x"
    )

    canvas.get_tk_widget().pack(
        fill="both",
        expand=True
    )

    # Generate the graph for the selected monitoring site
    def update_graph(event=None):

        site = selected_site.get()

        site_records = [
            record
            for record in measurements.values()
            if record["site"] == site
        ]

        # Sort measurements chronologically
        site_records.sort(
            key=lambda record: datetime.strptime(
                record["date"] + " " + record["time"],
                "%Y-%m-%d %H:%M:%S"
            )
        )

        axis.clear()

        if not site_records:
            axis.set_title("No measurements available")
            statistics_label.configure(
                text="No measurements available."
            )
            canvas.draw()
            return

        # Convert recorded dates and times to datetime values
        observation_dates = [
            datetime.strptime(
                record["date"] + " " + record["time"],
                "%Y-%m-%d %H:%M:%S"
            )
            for record in site_records
        ]

        snow_depths = [
            record["snow_depth_cm"]
            for record in site_records
        ]

        # Plot the snow depth measurements
        axis.plot(
            observation_dates,
            snow_depths,
            color="#244766",
            marker="o",
            markersize=7,
            linewidth=2,
            label="Snow Depth"
        )

        # Add a light shaded area beneath the line
        axis.fill_between(
            observation_dates,
            snow_depths,
            0,
            color="#8bb8d8",
            alpha=0.25
        )

        # Configure graph titles and axis labels
        axis.set_title(
            f"Snow Depth Over Time - {site}",
            fontsize=15,
            fontweight="bold",
            pad=15
        )

        axis.set_xlabel(
            "Observation Date and Time",
            fontsize=11
        )

        axis.set_ylabel(
            "Snow Depth (cm)",
            fontsize=11
        )

        # Snow depth cannot be negative
        axis.set_ylim(
            bottom=0,
            top=max(max(snow_depths) * 1.15, 1)
        )

        # Format dates automatically
        date_locator = mdates.AutoDateLocator()

        axis.xaxis.set_major_locator(
            date_locator
        )

        axis.xaxis.set_major_formatter(
            mdates.ConciseDateFormatter(
                date_locator
            )
        )

        # Add gridlines and legend
        axis.grid(
            True,
            linestyle="--",
            alpha=0.4
        )

        axis.legend(loc="best")

        # Calculate snow depth statistics
        observation_count = len(snow_depths)
        minimum_depth = min(snow_depths)
        maximum_depth = max(snow_depths)

        average_depth = (
            sum(snow_depths) / observation_count
        )

        latest_depth = snow_depths[-1]

        # Display the calculated statistics
        statistics_label.configure(
            text=(
                f"Observations: {observation_count}     "
                f"Minimum: {minimum_depth:g} cm     "
                f"Maximum: {maximum_depth:g} cm\n"
                f"Average: {average_depth:.2f} cm     "
                f"Latest: {latest_depth:g} cm"
            )
        )

        figure.tight_layout()

        # Clear previous navigation history
        graph_toolbar.update()

        canvas.draw()

    # Save the graph as a PNG image
    def save_graph():

        graph_path = filedialog.asksaveasfilename(
            parent=graph_window,
            title="Save SnowTrack Graph",
            initialdir=str(data_folder),
            initialfile="SnowTrack_Graph.png",
            defaultextension=".png",
            filetypes=[
                ("PNG Image", "*.png"),
                ("JPEG Image", "*.jpg"),
                ("PDF Document", "*.pdf")
            ]
        )

        if not graph_path:
            return

        try:
            figure.savefig(
                graph_path,
                dpi=200,
                bbox_inches="tight"
            )

            messagebox.showinfo(
                "Graph Saved",
                "Graph successfully saved to:\n\n"
                f"{graph_path}",
                parent=graph_window
            )

        except (OSError, ValueError) as error:
            messagebox.showerror(
                "Graph Save Error",
                f"Unable to save the graph.\n\n{error}",
                parent=graph_window
            )

    # Refresh graph button
    tk.Button(
        graph_controls,
        text="Refresh Graph",
        command=update_graph,
        width=14
    ).pack(
        side="left",
        padx=5,
        pady=5
    )

    # Save graph button
    tk.Button(
        graph_controls,
        text="Save Graph",
        command=save_graph,
        width=12
    ).pack(
        side="left",
        padx=5,
        pady=5
    )

    # Close graph window button
    tk.Button(
        graph_controls,
        text="Close",
        command=graph_window.destroy,
        width=10
    ).pack(
        side="right",
        padx=10,
        pady=5
    )

    # Update the graph when a different site is selected
    site_dropdown.bind(
        "<<ComboboxSelected>>",
        update_graph
    )

    # Display the initial graph
    update_graph()


# Calculate depth by projecting the snow point onto the calibrated gauge axis.
def calibrated_depth(a, b, snow, upper, lower):
    dx, dy = b[0] - a[0], b[1] - a[1]
    length_squared = dx * dx + dy * dy
    if length_squared < 25 or not upper > lower >= 0:
        raise ValueError("Select distinct gauge markings with valid upper and lower values.")
    fraction = ((snow[0] - a[0]) * dx + (snow[1] - a[1]) * dy) / length_squared
    depth = upper + fraction * (lower - upper)
    if not math.isfinite(depth) or depth < 0:
        raise ValueError("Calculated depth is negative or invalid. Check the selected points.")
    return depth


# Inspect a photograph without changing the main viewer or measurement data.
def inspect_image():
    if current_image is None:
        messagebox.showwarning("No Photograph", "Open a photograph first.")
        return

    source = current_image.copy()
    inspected_file = current_file
    window = tk.Toplevel(root)
    window.title(f"SnowTrack - Image Inspection - {current_file.name}")
    window.geometry("1000x720")
    window.minsize(650, 400)
    window.configure(bg="#e8eef4")

    tk.Label(window, text="SnowTrack - Image Inspection",
             font=("Arial", 20, "bold"), bg="#244766",
             fg="white").pack(fill="x", ipady=12)
    controls = tk.Frame(window, bg="#d4dfe9")
    controls.pack(fill="x", padx=10, pady=8)
    status = tk.Label(window, bg="#244766", fg="white", anchor="w")
    status.pack(side="bottom", fill="x", ipady=5)
    canvas = tk.Canvas(window, bg="#303840", highlightthickness=0)
    canvas.pack(fill="both", expand=True, padx=10, pady=5)

    scale = 1.0
    offset_x = offset_y = 0.0
    fitting = True
    drag = None
    photo = None
    points = []
    measuring = False
    result = None
    upper_var = tk.StringVar(master=window, value="40")
    lower_var = tk.StringVar(master=window, value="20")
    guide = tk.StringVar(master=window, value="Enter two known gauge values, then click Start Measurement.")
    panel = tk.Frame(window, bg="#d4dfe9")
    panel.pack(fill="x", padx=10, pady=5, before=canvas)
    for label, variable in [("Upper mark (cm)", upper_var), ("Lower mark (cm)", lower_var)]:
        tk.Label(panel, text=label, bg="#d4dfe9").pack(side="left", padx=4)
        tk.Entry(panel, textvariable=variable, width=6).pack(side="left", padx=4)
    tk.Label(window, textvariable=guide, wraplength=850, bg="#e8eef4").pack(fill="x", before=canvas)

    # Render only the visible portion to avoid huge enlarged bitmaps.
    def redraw():
        nonlocal photo
        w, h = canvas.winfo_width(), canvas.winfo_height()
        if w < 2 or h < 2:
            return
        left = max(0, math.floor(-offset_x / scale))
        top = max(0, math.floor(-offset_y / scale))
        right = min(source.width, math.ceil((w - offset_x) / scale))
        bottom = min(source.height, math.ceil((h - offset_y) / scale))
        canvas.delete("all")
        if right > left and bottom > top:
            region = source.crop((left, top, right, bottom))
            region = region.resize((max(1, round(region.width * scale)),
                                    max(1, round(region.height * scale))),
                                   Image.Resampling.LANCZOS)
            photo = ImageTk.PhotoImage(region, master=window)
            canvas.create_image(offset_x + left * scale,
                                offset_y + top * scale,
                                image=photo, anchor="nw")
        for i, (px, py) in enumerate(points):
            x, y = offset_x + px * scale, offset_y + py * scale
            color = "#34d399" if i == 2 else "#38bdf8"
            canvas.create_oval(x-5, y-5, x+5, y+5, outline=color, width=2)
            canvas.create_text(x+12, y-10, text=str(i+1), fill=color, font=("Arial", 12, "bold"))
        status.configure(text=f"  Zoom: {scale * 100:.0f}% | Mouse wheel to zoom | Drag to pan")

    def center_image():
        nonlocal offset_x, offset_y
        offset_x = (canvas.winfo_width() - source.width * scale) / 2
        offset_y = (canvas.winfo_height() - source.height * scale) / 2
        redraw()

    def fit_image():
        nonlocal scale, fitting
        fitting = True
        scale = min(max(1, canvas.winfo_width() - 12) / source.width,
                    max(1, canvas.winfo_height() - 12) / source.height, 1.0)
        center_image()

    def actual_size():
        nonlocal scale, fitting
        fitting = False
        scale = 1.0
        center_image()

    def zoom(factor, x=None, y=None):
        nonlocal scale, offset_x, offset_y, fitting
        fitting = False
        if x is None:
            x = canvas.winfo_width() / 2
            y = canvas.winfo_height() / 2
        new_scale = max(min(0.05, (canvas.winfo_width() - 12) / source.width, (canvas.winfo_height() - 12) / source.height), min(8.0, scale * factor))
        ratio = new_scale / scale
        offset_x = x - (x - offset_x) * ratio
        offset_y = y - (y - offset_y) * ratio
        scale = new_scale
        redraw()

    def wheel(event):
        if event.delta:
            zoom(1.2 ** (event.delta / 120), event.x, event.y)
        return "break"

    def start_measurement():
        nonlocal measuring, result
        points.clear()
        result = None
        measuring = True
        apply_button.configure(state="disabled")
        guide.set("Click the upper known marking on the gauge. Right-drag to pan while selecting.")
        redraw()

    def cancel_measurement():
        nonlocal measuring, result
        measuring = False
        result = None
        points.clear()
        apply_button.configure(state="disabled")
        guide.set("Measurement cleared. Drag to pan or start again.")
        redraw()

    def apply_measurement():
        if result is None:
            return
        if current_file != inspected_file:
            messagebox.showwarning("Photograph Changed", "Return to the inspected photograph before applying its depth.", parent=window)
            return
        depth_var.set(f"{result:.1f}")
        window.destroy()

    def select_point(event):
        nonlocal measuring, result
        x = (event.x - offset_x) / scale
        y = (event.y - offset_y) / scale
        if not (0 <= x < source.width and 0 <= y < source.height):
            return
        points.append((x, y))
        redraw()
        if len(points) == 1:
            guide.set("Click the lower known marking on the same gauge.")
        elif len(points) == 2:
            guide.set("Click where the snow surface meets the gauge.")
        else:
            measuring = False
            try:
                upper, lower = float(upper_var.get()), float(lower_var.get())
                if not all(map(math.isfinite, (upper, lower))):
                    raise ValueError("Gauge values must be finite numbers.")
                result = calibrated_depth(*points, upper, lower)
                guide.set(f"Estimated depth: {result:.1f} cm. Verify before applying. Start again to recalibrate.")
                apply_button.configure(state="normal")
            except ValueError as error:
                guide.set(f"{error} Click Start Measurement to retry.")

    def start_drag(event):
        nonlocal drag, fitting
        if measuring:
            select_point(event)
            return
        fitting = False
        drag = (event.x, event.y, offset_x, offset_y)
        canvas.configure(cursor="fleur")

    def move_drag(event):
        nonlocal offset_x, offset_y
        if drag is not None:
            x, y, ox, oy = drag
            offset_x = ox + event.x - x
            offset_y = oy + event.y - y
            redraw()

    def end_drag(event):
        nonlocal drag
        drag = None
        canvas.configure(cursor="")

    def resize_view(event):
        if fitting:
            fit_image()
        else:
            redraw()

    for label, action in [("Zoom In +", lambda: zoom(1.25)),
                          ("Zoom Out -", lambda: zoom(0.8)),
                          ("Actual Size", actual_size), ("Fit Image", fit_image)]:
        tk.Button(controls, text=label, command=action, width=12).pack(side="left", padx=5, pady=5)
    tk.Button(controls, text="Close", command=window.destroy, width=10).pack(side="right", padx=5)
    tk.Button(panel, text="Start Measurement", command=start_measurement).pack(side="left", padx=5, pady=5)
    tk.Button(panel, text="Clear", command=cancel_measurement).pack(side="left", padx=5)
    apply_button = tk.Button(panel, text="Use Depth", command=apply_measurement, state="disabled")
    apply_button.pack(side="left", padx=5)
    canvas.bind("<MouseWheel>", wheel)
    canvas.bind("<Button-4>", lambda event: zoom(1.2, event.x, event.y))
    canvas.bind("<Button-5>", lambda event: zoom(1 / 1.2, event.x, event.y))
    canvas.bind("<ButtonPress-1>", start_drag)
    canvas.bind("<B1-Motion>", move_drag)
    canvas.bind("<ButtonRelease-1>", end_drag)
    def right_drag(event):
        nonlocal drag, fitting
        fitting = False
        drag = (event.x, event.y, offset_x, offset_y)
        canvas.configure(cursor="fleur")

    canvas.bind("<ButtonPress-3>", right_drag)
    canvas.bind("<B3-Motion>", move_drag)
    canvas.bind("<ButtonRelease-3>", end_drag)
    canvas.bind("<Configure>", resize_view)
    window.update_idletasks()
    fit_image()


# Display information about SnowTrack
def show_about():
    messagebox.showinfo(
        "About SnowTrack",
        "SnowTrack\n"
        "Snow Depth Monitoring Application\n\n"
        "Designed to monitor snow accumulation "
        "using photographs from remote cameras in Alaska.\n\n"
        "Features include photograph navigation, "
        "snow depth recording, CSV storage, "
        "and graphical data visualization.\n\n"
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


# Read the original camera capture timestamp from EXIF metadata
def extract_capture_timestamp(image):
    try:
        exif = image.getexif()
        # DateTimeOriginal is normally stored in the EXIF sub-IFD.
        original = exif.get_ifd(34665).get(36867) or exif.get(36867)
        if isinstance(original, bytes):
            original = original.decode("ascii")
        if not isinstance(original, str):
            return None
        return datetime.strptime(original.strip("\x00 "), "%Y:%m:%d %H:%M:%S")
    except (OSError, ValueError, TypeError, KeyError, SyntaxError, OverflowError):
        return None


# Restore saved observations or populate a new observation from EXIF
def restore_measurement(capture_timestamp=None):
    date_var.set("")
    time_var.set("")
    depth_var.set("")

    if current_file in measurements:
        record = measurements[current_file]
        site_var.set(record["site"])
        date_var.set(record["date"])
        time_var.set(record["time"])
        depth_var.set(str(record["snow_depth_cm"]))
        return "Saved observation"

    if capture_timestamp is not None:
        date_var.set(capture_timestamp.strftime("%Y-%m-%d"))
        time_var.set(capture_timestamp.strftime("%H:%M:%S"))
        return "EXIF capture time - verify before saving"

    return "No capture timestamp - enter date and time manually"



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
            capture_timestamp = extract_capture_timestamp(img)
            new_image = img.copy()

        current_image = new_image
        current_file = Path(file_path).resolve()

        display_image()
        timestamp_source = restore_measurement(capture_timestamp)

        record_button.configure(
            state="normal" if storage_ready else "disabled"
        )

        status_label.configure(
            text=f"Status: Loaded {current_file.name} | {timestamp_source}"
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
root.geometry("1250x850")
root.minsize(1100, 650)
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

# View snow depth graph button
graph_button = tk.Button(
    toolbar,
    text="View Graph",
    width=12,
    command=view_graph,
    bg="#244766",
    fg="white"
)
graph_button.pack(side="left", padx=5, pady=5)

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

# Sprint 3 image inspection controls
inspection_toolbar = tk.Frame(root, bg="#d4dfe9")
inspection_toolbar.pack(fill="x", padx=10, pady=(0, 5))
tk.Button(inspection_toolbar, text="Zoom Image", command=inspect_image,
          width=14).pack(side="left", padx=5, pady=4)
tk.Label(inspection_toolbar, text="Inspect staff gauge markings at higher magnification",
         bg="#d4dfe9", fg="#244766").pack(side="left", padx=5)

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
