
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
- [ ] Save measurements to a CSV file.
- [ ] Add graphs showing snow depth changes over time.
- [ ] Make at least six significant code commits.
- [ ] Update the roadmap as development progresses.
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

Measurements are currently stored in a Python dictionary using the photograph file path to identify each record.

The application accepts zero and positive decimal snow depth measurements while rejecting negative and nonnumeric values.

Observation dates and times are manually entered using the information displayed on the photographs.

Permanent CSV data storage will be implemented during the next development milestone.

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

### Sprint 2 Commit Tracking

- [x] Commit 1 - Create main SnowTrack graphical interface.
- [x] Commit 2 - Add photograph selection and display functionality.
- [x] Commit 3 - Add folder selection and photograph navigation.
- [ ] Commit 4 - Add snow depth measurement entry.
- [ ] Commit 5 - Add CSV data storage.
- [ ] Commit 6 - Add snow depth graphing.

## Sprint 3 - Testing and Improvements
Due: December 4, 2026

- [ ] Test the application using additional sample photographs.
- [ ] Refine snow depth graphs and data visualization.
- [ ] Improve the interface and error handling.
- [ ] Explore automatic gauge recognition using OpenCV.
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

Sprint 2 is currently in progress.

The main application interface, individual photograph selection, folder selection, photograph navigation, and manual snow depth measurement entry have been developed and successfully tested.

Three significant Sprint 2 code commits have been pushed to GitHub. The fourth development milestone has been completed and tested and is ready to be committed.

The next development task is to implement permanent CSV data storage so that recorded measurements can be saved, retrieved, and opened in Microsoft Excel.
