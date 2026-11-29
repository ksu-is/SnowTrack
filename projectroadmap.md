
# SnowTrack Project Roadmap

## Project Overview

SnowTrack is a Python application designed to organize photographs from remote cameras in Alaska, record snow depth measurements, and track snow accumulation over time.

The project will be developed individually for IS 3020 Application Development I.

## Sprint 1 - Project Setup and Research
Due: November 18, 2026

- [x] Complete Exercise 6 project proposal.
- [x] Enter SnowTrack in the Teams Projects spreadsheet.
- [x] Join the KSU-IS GitHub organization.
- [x] Create the SnowTrack GitHub team.
- [x] Create the SnowTrack repository.
- [x] Connect the team to the repository.
- [x] Update and commit README.md.
- [x] Research an existing Python image-viewing program.
- [x] Read and attempt to run the example code.
- [x] Document code evaluation findings.
- [x] Complete Sprint 1 Review and Log.

## Existing Python Code Evaluation

### Code Evaluated

Tkinter image viewer using the Pillow library.

Source:
https://pillowpython.com/guides/show-image/

Example file: tk_viewer.py

### Purpose

Evaluate existing Python code that opens and displays photographs in a graphical window. This functionality could be used in SnowTrack to display images collected from remote snow-monitoring cameras.

### Evaluation Tasks

- [x] Locate an existing Python image-viewing example.
- [x] Read and review the source code.
- [x] Attempt to run the program in Visual Studio Code.
- [x] Identify useful functions for SnowTrack.
- [x] Record results and problems encountered.

### Evaluation Results

I reviewed an existing Python example that uses Tkinter and Pillow to display a photograph.

The program uses Image.open() to load a photograph, thumbnail() to resize it, and ImageTk.PhotoImage() to display it in a Tkinter window.

My first attempt to run the program produced a ModuleNotFoundError because the Pillow library was not installed.

I installed Pillow 13.0.0 using pip and ran the program again.

The second attempt was successful. A Tkinter window opened and displayed a photograph from a snow-monitoring camera showing two different types of staff gauges.

This example could be useful for developing SnowTrack's image-viewing functionality. However, it currently displays only one photograph and does not provide controls for browsing images or recording measurements.

I plan to use this example as a starting point and expand its functionality during Sprint 2.

## Sprint 2 - Application Development
Due: November 30, 2026

- [x] Create the main Python application.
- [x] Develop a graphical interface using Tkinter.
- [x] Add the ability to select and open image files.
- [x] Display photographs in the application.
- [x] Add navigation controls for browsing multiple photographs.
- [x] Add manual snow depth measurement entry.
- [x] Save measurements to a CSV file.
- [x] Add graphs showing snow depth changes over time.
- [ ] Make at least six significant code commits.
- [x] Update the roadmap as development progresses.
- [ ] Complete Sprint 2 Review and Log.

### Sprint 2 Development Log

#### November 28, 2026 - Main Application Interface

Created SnowTrack.py as the main application file while preserving the original tk_viewer.py example from Sprint 1.

The initial application includes:

- Main Tkinter application window.
- SnowTrack title and subtitle.
- Application toolbar.
- About button with project information.
- Exit button.
- Photograph display area.
- Application status bar.
- Resizable application window.

The initial interface provides the foundation for adding image selection, photograph navigation, snow depth measurements, and data storage.

Successfully committed and pushed the initial application to GitHub.

#### November 28, 2026 - Photograph Selection and Display

Expanded SnowTrack to allow users to select and display individual photographs instead of relying on a hardcoded image filename.

The updated application includes:

- Open Image button.
- File selection dialog.
- Support for JPG, JPEG, and PNG photographs.
- Image loading and display using Pillow.
- Dynamic image resizing while maintaining image proportions.
- Display of the selected filename in the status bar.
- Error handling for invalid image files.

Successfully committed and pushed the updated application to GitHub.

#### November 28, 2026 - Folder Selection and Photograph Navigation

Expanded SnowTrack to allow users to select an entire folder of photographs and browse through the collection.

The updated application includes:

- Open Folder button.
- Previous and Next navigation buttons.
- Automatic sorting of photographs by filename.
- Image counter showing the current photograph and total number of photographs.
- Automatic disabling of navigation buttons at the beginning and end of the collection.
- Warning message when a selected folder contains no supported photographs.
- Continued support for individual photograph selection.

Created a separate test image folder outside the GitHub repository containing three photographs from a snow-monitoring camera.

Keeping the test photographs outside the public repository allows the application to access local images without uploading workplace photographs to GitHub.

Successfully committed and pushed the folder navigation functionality to GitHub.

#### November 28, 2026 - Snow Depth Measurement Entry

Expanded SnowTrack to allow users to manually record snow depth measurements associated with individual photographs.

The updated application includes:

- Monitoring site identification field.
- Observation date field.
- Observation time field.
- Snow depth measurement field in centimeters.
- Record Measurement button.
- Recorded measurement counter.
- Confirmation message after recording a measurement.
- Retrieval of previously recorded measurements when navigating photographs.
- Ability to update existing measurements without creating duplicate records.
- Input validation for monitoring site, date, time, and snow depth.
- Warning message before exiting with temporarily stored measurements.

During this development milestone, measurements were stored temporarily in a Python dictionary using the photograph file path to identify each record.

The application accepts zero and positive decimal snow depth measurements while rejecting negative and nonnumeric values.

Observation dates and times are manually entered using the information displayed on the photographs.

Successfully committed and pushed the measurement entry and validation functionality to GitHub.

#### November 28, 2026 - Permanent CSV Data Storage

Expanded SnowTrack to permanently store recorded snow depth measurements in a CSV file.

The updated application includes:

- Automatic saving of recorded measurements.
- Automatic retrieval of saved measurements when the application starts.
- Updating existing measurements without creating duplicate records.
- Export CSV button.
- Open Data Folder button.
- Display of the permanent data file location.
- Error handling for inaccessible or locked data files.
- Temporary file writing to protect previously saved measurements.

The application uses Python's built-in csv module to read and write measurement records.

The CSV file contains the following six columns:

- Monitoring site.
- Observation date.
- Observation time.
- Photograph filename.
- Snow depth in centimeters.
- Full photograph file path.

The data file is named snow_measurements.csv and is stored in the SnowTrack_Data folder within the user's Documents directory.

The data folder is located outside the public GitHub repository to prevent measurement data and local photograph paths from being unintentionally uploaded.

Measurements are automatically saved when the Record Measurement button is clicked. The application no longer loses recorded measurements when it closes.

The CSV file can be opened in Microsoft Excel for additional analysis.

The application also allows users to export a separate copy of the measurement data.

The full photograph file path is used to identify individual records and prevent duplicate measurements. Moving or renaming photographs may affect the application's ability to associate them with previously recorded measurements.

Successfully committed and pushed the permanent CSV data storage and export functionality to GitHub.

#### November 28, 2026 - Snow Depth Graphing and Visualization

Expanded SnowTrack to display recorded snow depth measurements graphically over time.

Installed Matplotlib 3.11.2 using pip in the Visual Studio Code terminal.

The installation also included the supporting dependencies required by Matplotlib.

The updated application includes:

- View Graph button in the main application toolbar.
- Separate graph window using Tkinter.
- Matplotlib line graph displaying snow depth over time.
- Monitoring site selection dropdown.
- Chronological sorting of observation dates and times.
- Snow depth measurements displayed in centimeters.
- Graph titles, axis labels, gridlines, and legend.
- Shaded area beneath the snow depth line.
- Observation count.
- Minimum snow depth statistic.
- Maximum snow depth statistic.
- Average snow depth statistic.
- Latest recorded snow depth statistic.
- Zoom and pan controls.
- Home button to restore the original graph view.
- Refresh Graph button.
- Save Graph button.
- Support for PNG, JPEG, and PDF graph export.
- Warning message when no recorded measurements are available.

The graphing functionality uses previously saved measurements without requiring users to reenter data or open photographs.

Observation dates and times are used to position measurements chronologically on the horizontal axis. Snow depth in centimeters is displayed on the vertical axis.

Measurements are filtered by monitoring site to prevent data from different monitoring locations from being combined into a single graph.

The graph is displayed in a separate window so users can continue accessing the main SnowTrack application.

The graphing functionality provides a visual method for reviewing snow accumulation and changes in snow depth over time.

New monitoring sites become available in the dropdown when the graph window is reopened.

### Sprint 2 Testing Log

#### November 28, 2026 - Initial Interface Testing

- [x] Verify that the application launches without errors.
- [x] Verify that the graphical interface displays correctly.
- [x] Test the About button.
- [x] Test window resizing.
- [x] Test the Exit button.

All five initial interface tests passed. No errors were encountered during testing.

#### November 28, 2026 - Photograph Selection Testing

- [x] Verify that the application launches with the Open Image button.
- [x] Verify that the file selection dialog opens.
- [x] Load an actual snow-monitoring photograph.
- [x] Verify that the photograph displays correctly.
- [x] Verify that the photograph maintains its proportions.
- [x] Verify that the filename appears in the status bar.
- [x] Test dynamic image resizing.
- [x] Test canceling the file selection dialog.
- [x] Test invalid file error handling.

All planned photograph selection tests passed.

Invalid file handling was tested by attempting to open README.md as a photograph. SnowTrack displayed an appropriate error message, retained the previously loaded photograph, and continued running without crashing.

Canceling the file selection dialog also retained the previously loaded photograph.

#### November 28, 2026 - Folder Navigation Testing

- [x] Verify that the application launches with the new navigation controls.
- [x] Test the Open Folder selection dialog.
- [x] Load photographs from the test image folder.
- [x] Verify that the image counter displays the correct number of photographs.
- [x] Test the Next button.
- [x] Test the Previous button.
- [x] Verify that Previous is disabled on the first photograph.
- [x] Verify that Next is disabled on the last photograph.
- [x] Test canceling folder selection.
- [x] Test the warning message for an empty folder.
- [x] Verify that individual photograph selection still works.
- [x] Test dynamic image resizing.

All twelve planned folder navigation tests passed.

The application successfully displayed and navigated three snow-monitoring photographs. The navigation buttons disabled correctly at the beginning and end of the collection.

Opening an individual photograph correctly changed the image counter to Image 1 of 1.

#### November 28, 2026 - Snow Depth Measurement Testing

- [x] Verify that the application launches with the measurement panel.
- [x] Verify that Record Measurement is disabled before loading a photograph.
- [x] Load the folder containing three monitoring photographs.
- [x] Record a valid snow depth measurement.
- [x] Verify that the recorded measurement counter increases.
- [x] Record measurements for all three photographs.
- [x] Return to a previous photograph and verify its measurement is restored.
- [x] Update an existing measurement without creating a duplicate.
- [x] Verify that negative snow depth values are rejected.
- [x] Verify that nonnumeric snow depth values are rejected.
- [x] Verify that invalid observation dates are rejected.
- [x] Verify that invalid observation times are rejected.
- [x] Verify that a blank monitoring site is rejected.
- [x] Verify that zero and decimal snow depth values are accepted.
- [x] Verify that exiting displays a warning about losing temporary measurements.

All planned measurement entry and input validation tests passed.

Three photographs were used to test recording, retrieving, and updating snow depth measurements.

Previously recorded measurements were retained when navigating between photographs. Updating an existing measurement did not increase the number of recorded measurements.

Invalid inputs produced appropriate warning or error messages.

The snow depth values used during testing were illustrative test values and are not verified scientific observations.

#### November 28, 2026 - CSV Data Storage Testing

- [x] Verify that the application launches with the new CSV controls.
- [x] Verify automatic CSV file creation.
- [x] Record and save three test measurements.
- [x] Verify that the Open Data Folder button opens the correct folder.
- [x] Open the CSV file in Microsoft Excel.
- [x] Verify that measurements survive an application restart.
- [x] Verify that saved measurements populate the input fields.
- [x] Update an existing measurement without creating a duplicate.
- [x] Test CSV export functionality.
- [x] Test canceling CSV export.
- [x] Verify that invalid measurement inputs are still rejected.
- [x] Test locked CSV file error handling.

All planned CSV data storage tests passed.

The application successfully created the snow_measurements.csv file in the SnowTrack_Data folder and saved three test measurements.

The CSV file was opened in Microsoft Excel to verify that all six columns and three measurement records were present.

The following test measurements were recorded:

| Monitoring Site | Date | Time | Snow Depth (cm) |
| --- | --- | --- | --- |
| Farm 1 | 2026-10-16 | 16:54:19 | 0 |
| Farm 1 | 2026-10-17 | 10:30:11 | 3.5 |
| Farm 1 | 2026-10-18 | 17:00:03 | 5 |

These measurements were used for software testing and are not verified scientific observations.

The application was closed and restarted to verify that the recorded measurements were permanently stored and could be retrieved.

Previously recorded measurements were successfully restored when their associated photographs were opened.

CSV export and error handling were also tested successfully.

Microsoft Excel may lock the main CSV file while it is open. The application includes error handling to prevent a failed save from replacing previously stored measurements.

Permanent CSV storage provides the foundation for displaying snow depth measurements graphically over time.

#### November 28, 2026 - Snow Depth Graphing Testing

- [x] Verify that Matplotlib installs successfully.
- [x] Verify that the updated application launches without errors.
- [x] Verify that previously saved measurements load automatically.
- [x] Verify that View Graph opens a separate graph window.
- [x] Verify that Farm 1 appears in the monitoring site dropdown.
- [x] Verify that measurements appear in chronological order.
- [x] Verify that graph titles, axis labels, and measurement units are correct.
- [x] Verify that calculated snow depth statistics are correct.
- [x] Test graph zooming and panning.
- [x] Test the Home button to restore the original graph.
- [x] Test saving the graph as a PNG image.
- [x] Verify the saved graph image.
- [x] Test canceling graph export.
- [x] Verify that Refresh Graph reflects updated measurements.
- [x] Test graphing measurements from separate monitoring sites.
- [x] Test the warning when no measurements are available.
- [x] Verify that closing the graph returns to the main application.
- [x] Verify that existing photograph navigation and CSV storage remain functional.

All planned graphing tests passed.

The application successfully generated a snow depth graph using the three previously saved test measurements from Farm 1.

The initial graph displayed snow depth measurements of 0, 3.5, and 5 centimeters in chronological order.

The calculated statistics were verified against the original test measurements.

| Statistic | Expected Result | Actual Result |
| --- | --- | --- |
| Observation Count | 3 | 3 |
| Minimum Snow Depth | 0 cm | 0 cm |
| Maximum Snow Depth | 5 cm | 5 cm |
| Average Snow Depth | 2.83 cm | 2.83 cm |
| Latest Snow Depth | 5 cm | 5 cm |

The graph correctly displayed the monitoring site, observation dates and times, snow depth measurements, and calculated statistics.

The graph controls and export functionality were tested successfully.

The existing photograph viewing, navigation, measurement entry, and permanent CSV storage functionality remained operational.

### Sprint 2 Commit Tracking

- [x] Commit 1 - Create main SnowTrack graphical interface.
- [x] Commit 2 - Add photograph selection and display functionality.
- [x] Commit 3 - Add folder selection and photograph navigation.
- [x] Commit 4 - Add snow depth measurement entry.
- [x] Commit 5 - Add CSV data storage.
- [ ] Commit 6 - Add snow depth graphing.

### Python Libraries and Modules

The following Python libraries and modules are currently used in SnowTrack:

- Tkinter - Graphical user interface.
- Pillow - Photograph loading, resizing, and display.
- Matplotlib - Snow depth graphing and visualization.
- pathlib - File and directory management.
- datetime - Observation date and time validation.
- math - Numeric measurement validation.
- csv - Permanent measurement data storage.
- os - Windows data folder access.
- shutil - CSV file export.

### Application Requirements

SnowTrack currently runs on Windows using Python 3.14.

The following external Python libraries have been installed and successfully tested:

- Pillow 13.0.0 - Photograph loading, resizing, and display.
- Matplotlib 3.11.2 - Snow depth graphing and visualization.

The following supporting dependencies were automatically installed with Matplotlib:

- NumPy 2.5.5
- ContourPy 1.4.0
- Cycler 0.12.1
- FontTools 4.69.1
- KiwiSolver 1.5.1
- PyParsing 3.3.3

### Library Installation

Install the required external Python libraries using the following terminal commands:

    python -m pip install Pillow
    python -m pip install matplotlib

Matplotlib and its supporting dependencies were successfully installed on November 28, 2026.

The installation produced PATH warnings related to supporting command-line utilities for NumPy and FontTools. These warnings did not prevent successful installation or affect the tested functionality of SnowTrack.

The application was successfully executed after installation, and the graphing functionality was tested using previously recorded snow depth measurements.

No additional configuration was required following the Matplotlib installation.

### Running SnowTrack

Run the application from Visual Studio Code or use the following terminal command from the project directory:

    python SnowTrack.py

The application automatically loads previously saved measurements from the SnowTrack_Data folder in the user's Documents directory.

### Application Data Organization

The application source code and project documentation are stored in the SnowTrack GitHub repository.

Test photographs are stored separately in the SnowTrack_Test_Images folder within Documents.

Measurement records are stored in the SnowTrack_Data folder within Documents.

The following directory structure is used during development and testing:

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

Keeping photographs and measurement data outside the public repository helps prevent the unintended publication of workplace data.

### Current Application Limitations

- Snow depth measurements are entered manually by reviewing photographs.
- Automatic staff gauge recognition has not been implemented.
- Observation dates and times are entered manually.
- Direct retrieval of photographs from remote camera networks has not been implemented.
- Measurements are associated with photograph file paths.
- Moving or renaming photographs may affect measurement retrieval.
- Changes entered into measurement fields must be recorded before navigating to another photograph.
- The Open Data Folder function is currently designed for Windows.
- Monitoring site names must be entered consistently to ensure measurements are grouped correctly.
- Newly added monitoring sites require reopening the graph window to update the site dropdown.
- The main CSV file should be closed in Excel before recording additional measurements.

## Sprint 3 - Testing and Improvements
Due: December 4, 2026

- [ ] Test the application using additional sample photographs.
- [ ] Refine snow depth graphs and data visualization.
- [ ] Improve the interface and error handling.
- [ ] Explore automatic gauge recognition using OpenCV.
- [ ] Evaluate automatic extraction of observation dates and times.
- [ ] Continue committing code improvements.
- [ ] Create the project PowerPoint slide.
- [ ] Upload the slide to D2L and GitHub.

## Final Presentation
Due: December 14, 2026

- [ ] Prepare a demonstration of SnowTrack.
- [ ] Explain the Python tools and libraries used.
- [ ] Demonstrate completed application features.
- [ ] Schedule the project presentation in Microsoft Teams.
- [ ] Present and record the project demonstration.

## Project Status

Last updated: November 28, 2026

Sprint 1 has been completed and the Sprint 1 Review and Log has been submitted in D2L.

The SnowTrack GitHub team and repository have been created within the KSU-IS organization. The README.md has been updated and committed, and an existing Tkinter/Pillow image-viewing example has been reviewed and successfully tested using a snow-monitoring photograph.

All six planned Sprint 2 development milestones have been completed and tested.

The following application features are currently operational:

- Main graphical interface.
- Individual photograph selection and display.
- Folder selection and photograph navigation.
- Dynamic photograph resizing.
- Manual snow depth measurement entry.
- Measurement input validation.
- Permanent CSV data storage.
- Automatic retrieval of saved measurements.
- CSV export and Microsoft Excel compatibility.
- Snow depth graphing using Matplotlib.
- Monitoring site selection.
- Snow depth statistical calculations.
- Graph navigation and image export.

Five significant Sprint 2 code commits have been pushed to GitHub. The sixth development milestone has been completed and tested and is ready to be committed.

All required Python libraries have been successfully installed, and the application is operational on Windows using Python 3.14.

The remaining Sprint 2 tasks are to commit and push the final code changes, verify all six significant code commits in GitHub, and complete the Sprint 2 Review and Log in D2L.

Sprint 3 will focus on additional testing, application improvements, potential automated image analysis, and preparation of the final project presentation.
