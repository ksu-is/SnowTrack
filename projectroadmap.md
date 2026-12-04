
# SnowTrack Project Roadmap

## Project Overview

SnowTrack is a Python application designed to organize photographs from remote cameras in Alaska, record snow depth measurements, and track snow accumulation over time.

This is an individual project developed for IS 3020 Application Development I.

## Sprint 1 - Project Setup and Research

Due: November 18, 2026

- [x] Complete Exercise 6 project proposal.
- [x] Enter SnowTrack in the Teams Projects spreadsheet.
- [x] Join the KSU-IS GitHub organization.
- [x] Create the SnowTrack GitHub team and repository.
- [x] Connect the team to the repository.
- [x] Update and commit README.md.
- [x] Research and evaluate existing Python image-viewing code.
- [x] Document code evaluation findings.
- [x] Complete Sprint 1 Review and Log.

### Existing Python Code Evaluation

Source: https://pillowpython.com/guides/show-image/

Example file: tk_viewer.py

The example uses Tkinter and Pillow to load, resize, and display photographs using Image.open(), thumbnail(), and ImageTk.PhotoImage().

The first attempt to run the program produced a ModuleNotFoundError because Pillow was not installed. After installing Pillow 13.0.0 using pip, the program successfully displayed a photograph from a snow-monitoring camera.

The example provided a starting point for SnowTrack but lacked photograph navigation, measurement entry, and data storage.

The original example was retained in the repository for reference.

## Sprint 2 - Application Development

Due: November 30, 2026

- [x] Create the main Python application.
- [x] Develop the Tkinter graphical interface.
- [x] Add individual photograph selection and display.
- [x] Add folder selection and photograph navigation.
- [x] Add manual snow depth measurement entry.
- [x] Implement permanent CSV data storage.
- [x] Add snow depth graphing and statistics.
- [x] Complete six significant code commits.
- [x] Update the project roadmap.
- [x] Complete Sprint 2 Review and Log.

### Sprint 2 Development Log

Date: November 28, 2026

#### Commit 1 - Main Application Interface

Created SnowTrack.py as the main application file.

Features:

- Resizable Tkinter application window.
- Application title, toolbar, and status bar.
- Photograph display area.
- About and Exit buttons.

Testing:

- Application launch.
- Interface display and window resizing.
- About and Exit buttons.

Result: All five initial interface tests passed.

#### Commit 2 - Photograph Selection and Display

Features:

- Open Image button and file selection dialog.
- Support for JPG, JPEG, and PNG photographs.
- Photograph loading and display using Pillow.
- Dynamic resizing while maintaining image proportions.
- Filename displayed in the status bar.
- Invalid image error handling.

Testing:

- Opening and displaying photographs.
- Dynamic resizing and image proportions.
- Canceling file selection.
- Invalid file handling.

Result: All planned tests passed. Canceling file selection or attempting to open an invalid file retained the previously loaded photograph.

#### Commit 3 - Folder Selection and Photograph Navigation

Features:

- Open Folder button.
- Previous and Next navigation buttons.
- Photographs sorted by filename.
- Current photograph and total photograph counter.
- Automatic disabling of navigation buttons at collection boundaries.
- Empty folder warning.
- Continued support for individual photograph selection.

Testing:

- Folder selection and photograph navigation.
- Image counter accuracy.
- Navigation button behavior.
- Canceling folder selection.
- Empty folder handling.
- Individual photograph selection.
- Dynamic image resizing.

Result: All twelve planned tests passed using three snow-monitoring photographs.

Test photographs were stored outside the GitHub repository to prevent the unintended publication of workplace photographs.

#### Commit 4 - Snow Depth Measurement Entry

Features:

- Monitoring site identification.
- Observation date and time fields.
- Snow depth entry in centimeters.
- Record Measurement button.
- Recorded measurement counter.
- Retrieval and updating of previously recorded measurements.
- Input validation.

Measurements were initially stored in a Python dictionary using the photograph file path as the record identifier.

Testing:

- Recording and retrieving measurements.
- Updating records without creating duplicates.
- Acceptance of zero and positive decimal measurements.
- Rejection of negative and nonnumeric measurements.
- Validation of dates, times, and monitoring site names.
- Warning before exiting with temporarily stored measurements.

Result: All planned measurement entry and validation tests passed.

#### Commit 5 - Permanent CSV Data Storage

Features:

- Automatic CSV file creation.
- Permanent storage of recorded measurements.
- Automatic retrieval of saved measurements.
- Updating existing records without creating duplicates.
- Export CSV button.
- Open Data Folder button.
- Display of the data file location.
- Locked file and storage error handling.
- Temporary file writing to protect existing records.

The application uses Python's built-in csv module.

The CSV file contains six fields:

- Monitoring site.
- Observation date.
- Observation time.
- Photograph filename.
- Snow depth in centimeters.
- Full photograph file path.

Measurements are saved when Record Measurement is selected.

Testing:

- Automatic CSV creation.
- Recording and updating measurements.
- Opening the CSV file in Microsoft Excel.
- Retrieving measurements after restarting SnowTrack.
- CSV export and cancellation.
- Locked file error handling.
- Continued input validation.

Result: All planned CSV storage tests passed.

The following measurements were used during Sprint 2 testing:

| Monitoring Site | Date | Time | Snow Depth (cm) |
| --- | --- | --- | --- |
| Farm 1 | 2026-10-16 | 16:54:19 | 0 |
| Farm 1 | 2026-10-17 | 10:30:11 | 3.5 |
| Farm 1 | 2026-10-18 | 17:00:03 | 5 |

These are illustrative software test values and are not verified scientific observations.

#### Commit 6 - Snow Depth Graphing and Visualization

Installed Matplotlib 3.11.2 to display snow depth measurements over time.

Features:

- View Graph button.
- Separate graph window.
- Monitoring site selection.
- Chronological sorting of measurements.
- Snow depth line graph with shaded area.
- Graph titles, axis labels, gridlines, and legend.
- Observation count.
- Minimum, maximum, average, and latest snow depth statistics.
- Graph zoom, pan, and Home controls.
- Refresh Graph button.
- Save Graph button.
- PNG, JPEG, and PDF graph export.
- Warning when no measurements are available.

Testing:

- Graph creation using saved measurements.
- Chronological sorting and measurement units.
- Monitoring site filtering.
- Statistical calculations.
- Graph navigation and refresh controls.
- PNG export and export cancellation.
- Empty dataset handling.
- Continued photograph navigation and CSV functionality.

Result: All planned graphing tests passed.

The calculated statistics were verified against the original Sprint 2 test measurements.

| Statistic | Expected | Actual |
| --- | --- | --- |
| Observation Count | 3 | 3 |
| Minimum Snow Depth | 0 cm | 0 cm |
| Maximum Snow Depth | 5 cm | 5 cm |
| Average Snow Depth | 2.83 cm | 2.83 cm |
| Latest Snow Depth | 5 cm | 5 cm |

### Sprint 2 Commit Tracking

- [x] Commit 1 - Create main SnowTrack graphical interface.
- [x] Commit 2 - Add photograph selection and display functionality.
- [x] Commit 3 - Add folder selection and photograph navigation.
- [x] Commit 4 - Add snow depth measurement entry.
- [x] Commit 5 - Add CSV data storage.
- [x] Commit 6 - Add snow depth graphing.

All six development milestones were completed, tested, committed, and pushed to GitHub.

## Sprint 3 - Testing and Improvements

Due: December 4, 2026

- [x] Improve photograph inspection functionality.
- [x] Implement automatic observation date and time extraction.
- [x] Develop semi-automated snow depth measurement.
- [x] Test new features using existing monitoring photographs.
- [x] Verify continued measurement recording and graphing functionality.
- [x] Complete three additional significant code commits.
- [x] Create the project marketing PowerPoint slide.
- [x] Submit the PowerPoint slide to D2L.
- [x] Upload the PowerPoint slide to GitHub.
- [x] Update the project roadmap.

### Sprint 3 Development Log

Date: December 4, 2026

#### Commit 1 - Image Zoom and Staff Gauge Inspection

Added a separate image inspection window to improve the visibility of staff gauge markings.

Features:

- Zoom Image button.
- Zoom In and Zoom Out buttons.
- Mouse wheel zooming.
- Click and drag image panning.
- Actual Size button.
- Fit Image button.
- Current magnification display.
- Maximum magnification of 800 percent.
- Preservation of the original photograph.

Testing:

- Opening and closing the inspection window.
- Zooming using buttons and the mouse wheel.
- Image panning.
- Actual size and fit-to-window controls.
- Window resizing.
- Continued photograph navigation and measurement functionality.

Result: All fourteen planned image inspection tests passed.

The inspection window improves the ability to read staff gauge markings without modifying the original photograph.

Commit: Add image zoom and staff gauge inspection functionality.

#### Commit 2 - Automatic EXIF Date and Time Extraction

Added automatic extraction of photograph capture dates and times using EXIF metadata.

Features:

- Automatic population of observation date and time fields.
- Timestamp extraction when navigating between photographs.
- Preservation of previously saved observation timestamps.
- Manual correction of extracted timestamps.
- Manual entry when capture metadata is unavailable.
- Status bar identification of the timestamp source.
- Retention of the monitoring site name between photographs.

Testing:

- Automatic date and time extraction from Bushnell photographs.
- Navigation between photographs.
- Manual measurement entry.
- Recording and retrieving saved measurements.
- Updating existing measurements.
- Retention of the monitoring site name.
- Clearing the snow depth field for unrecorded photographs.

Result: The tested timestamp extraction, navigation, and measurement recording functions passed.

One Bushnell test photograph contained an EXIF capture timestamp of 2026-10-16 16:54:20. The timestamp printed on the photograph was 16:54:19.

The application uses the embedded EXIF timestamp and allows manual correction before recording.

Brinno PNG photographs were also considered during development. Filename-based timestamp extraction was identified as a future improvement for photographs without EXIF capture metadata.

Commit: Add automatic EXIF date and time extraction.

#### Commit 3 - Semi-Automated Snow Depth Measurement

Developed a three-point calibration tool within the image inspection window.

The tool calculates estimated snow depth using two known staff gauge markings and the point where the snow surface intersects the gauge.

Features:

- Adjustable upper and lower reference values.
- Start Measurement button.
- Three-point reference selection.
- Visual reference point markers.
- Automatic snow depth calculation in centimeters.
- Clear button to reset the measurement.
- Use Depth button to transfer the calculated value.
- User verification before permanent recording.
- Support for numbered and colored staff gauges.

Measurement procedure:

1. Open a photograph and select Zoom Image.
2. Enter two known staff gauge measurement values.
3. Select Start Measurement.
4. Click the upper reference marking.
5. Click the lower reference marking.
6. Click the point where the snow surface intersects the gauge.
7. Review the calculated snow depth.
8. Select Use Depth.
9. Verify and record the measurement.

The calculation uses the pixel positions of the selected points and the known distance between reference markings. The reference points must be selected from the same staff gauge.

Testing:

- Calibration using 100 cm and 50 cm reference markings.
- Calibration using 40 cm and 20 cm reference markings.
- Measurement using numbered staff gauges.
- Measurement using colored staff gauges.
- Measurement at different magnification levels.
- Transfer of calculated depth to the main application.
- Recording calculated measurements to CSV.
- Updating previously recorded measurements.
- Verification of updated graph measurements.

Example test results:

| Photograph Condition | Upper Reference | Lower Reference | Estimated Depth |
| --- | --- | --- | --- |
| No visible snow | 100 cm | 50 cm | 2.0 cm |
| Snow-covered ground | 40 cm | 20 cm | 2.7 cm |

Result: All seven final assisted measurement checklist tests passed.

The snow-free photograph produced an estimated depth of 2.0 cm rather than the expected 0 cm. This demonstrates the effect of reference point placement, gauge positioning, and potential perspective distortion.

The feature is semi-automated because the user identifies the reference markings and snow surface. Fully automatic staff gauge recognition and snow surface detection have not been implemented.

The calculated measurements have not been independently validated for scientific accuracy.

Commit: Add semi-automated snow depth measurement tool.

### Sprint 3 Commit Tracking

- [x] Add image zoom and staff gauge inspection functionality.
- [x] Add automatic EXIF date and time extraction.
- [x] Add semi-automated snow depth measurement tool.

All three code improvements were tested, committed, and pushed to GitHub.

## Application Requirements

### Development Environment

- Windows.
- Python 3.14.
- Visual Studio Code.
- GitHub Desktop.

### Python Libraries and Modules

| Library or Module | Purpose |
| --- | --- |
| Tkinter | Graphical user interface |
| Pillow 13.0.0 | Image loading, resizing, display, and EXIF extraction |
| Matplotlib 3.11.2 | Graphing and visualization |
| pathlib | File and directory management |
| datetime | Timestamp processing and validation |
| math | Numeric validation and measurement calculations |
| csv | Permanent measurement storage |
| os | Windows data folder access |
| shutil | CSV file export |

### Library Installation

Install the required external libraries using the terminal:

    python -m pip install Pillow
    python -m pip install matplotlib

Supporting Matplotlib dependencies are installed automatically.

Installation produced minor PATH warnings related to supporting command-line utilities. These warnings did not affect application functionality.

No additional external libraries were required for Sprint 3.

### Running SnowTrack

Run SnowTrack.py from Visual Studio Code or use the following terminal command from the project directory:

    python SnowTrack.py

Previously saved measurements are loaded automatically when the application starts.

## Application Data Organization

Source code and documentation are stored in the SnowTrack GitHub repository.

Test photographs and measurement records are stored separately in the user's Documents directory.

    Documents/
        GitHub/
            SnowTrack/
                SnowTrack.py
                tk_viewer.py
                README.md
                projectroadmap.md
                LICENSE
                .gitignore
        SnowTrack_Test_Images/
            Test photographs
        SnowTrack_Data/
            snow_measurements.csv

Keeping photographs and measurement records outside the repository helps prevent the unintended publication of workplace data and local file paths.

## Current Application Limitations

- Fully automatic staff gauge recognition and snow surface detection have not been implemented.
- Semi-automated measurements require user-selected reference points.
- Measurement accuracy depends on image quality, gauge positioning, and reference point placement.
- Perspective distortion is not corrected.
- Scientific measurement accuracy has not been independently validated.
- Automatic timestamp extraction requires valid EXIF capture metadata.
- Filename-based timestamp extraction has not been implemented.
- Monitoring site names must be entered manually and verified when changing sites.
- Direct retrieval of photographs from remote camera networks has not been implemented.
- Moving or renaming photographs may affect retrieval of associated measurements.
- Measurements must be recorded before navigating to another photograph.
- The Open Data Folder function is designed for Windows.
- Newly added monitoring sites require reopening the graph window to update the site selection.
- The main CSV file should be closed in Excel before recording additional measurements.

## Future Development

- Explore fully automatic staff gauge recognition and snow surface detection.
- Evaluate OpenCV and other image-processing methods.
- Add filename-based timestamp extraction for cameras without EXIF metadata.
- Explore automatic monitoring site identification.
- Develop persistent calibration settings for individual cameras and staff gauges.
- Evaluate perspective correction and measurement accuracy.
- Compare calculated measurements with independently collected field observations.
- Explore direct access to remote monitoring camera networks.
- Improve record identification when photographs are moved or renamed.

## Final Presentation

Due: December 14, 2026

- [ ] Schedule the project presentation in Microsoft Teams.
- [ ] Prepare the SnowTrack application demonstration.
- [ ] Explain the project purpose and original code source.
- [ ] Explain the Python libraries and development process.
- [ ] Demonstrate photograph selection and navigation.
- [ ] Demonstrate image zoom and staff gauge inspection.
- [ ] Demonstrate automatic timestamp extraction.
- [ ] Demonstrate semi-automated snow depth measurement.
- [ ] Demonstrate CSV storage and graphing.
- [ ] Discuss development challenges, scope changes, and solutions.
- [ ] Explain current limitations and future development.
- [ ] Present and record the project demonstration.
- [ ] Submit presentation evidence to D2L.

## Project Status

Last updated: December 4, 2026

Sprint 1: Complete.

Sprint 2: Complete.

Sprint 3: Complete.

Final presentation: Pending.

SnowTrack is operational on Windows using Python 3.14. All six Sprint 2 development milestones and three Sprint 3 code improvements have been completed, functionally tested, committed, and pushed to GitHub.

The application supports photograph browsing, image inspection, automatic EXIF timestamp extraction, manual and semi-automated snow depth measurement, permanent CSV storage, and graphical analysis of recorded measurements.

The project marketing PowerPoint slide has been submitted to D2L and uploaded to GitHub.

The remaining course requirement is the final project presentation and submission of presentation evidence.
