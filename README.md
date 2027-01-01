# PySentinel – Automated System Health Monitor

## About the Project

PySentinel is a Python-based system health monitoring tool that I developed as part of my **SkillMe Python Internship – Week 2**.

In this version, I improved my Week 1 project by using Object-Oriented Programming (OOP). The program performs different system health checks, saves the results for future reference, and generates a summary showing how many checks passed and failed.

## Features

* Checks the total, used, and free disk space.
* Calculates the size of selected folders.
* Finds the largest files in a folder.
* Allows users to set a size limit for identifying large files.
* Uses a JSON configuration file to manage monitoring settings.
* Displays health-check results with colour-coded statuses.
* Saves monitoring results in `history.json`.
* Keeps a record of the latest 50 monitoring runs.
* Generates a summary of successful and failed checks.
* Tracks how many times individual health checks have failed.

## Project Structure

PySentinel/
│
├── checks.py
├── config.py
├── config.json
├── history.py
├── history.json
├── main.py
├── monitor.py
└── README.md


## Technologies Used

* **Python 3** – Used to develop the monitoring application.
* **Object-Oriented Programming (OOP)** – Used to organise the program using classes and methods.
* **JSON** – Used to store configuration settings and monitoring history.
* **os module** – Used for working with files and folders.
* **shutil module** – Used to collect disk usage information.
* **datetime module** – Used to record the date and time of monitoring runs.

## How to Run the Project

### 1. Clone the repository

```bash
git clone <your-github-repository-url>
```

### 2. Open the project folder

```bash
cd PySentinel
```

### 3. Run the health monitor

```bash
python main.py
```

### 4. View the monitoring summary

```bash
python main.py --summary
```

## Configuration

One improvement I made in Week 2 was adding a separate `config.json` file. This makes it easier to change monitoring settings without modifying the main Python code.

For example:

```json
{
    "disk_path": "C:\\",
    "folders_to_check": [
        "C:\\Users\\venka\\Downloads"
    ],
    "large_file_limit": 5,
    "large_file_threshold_mb": 100
}
```

Here, the program checks the C drive, scans the selected Downloads folder, displays the five largest files, and uses 100 MB as the large-file threshold.

## Sample Output

```text
================================
         PySentinel
================================

Disk Space Check
-------------------------------
Status: OK
Details: Total: 475.90 GB, Used: 108.15 GB, Free: 367.74 GB

Folder Size Check
-------------------------------
Status: OK
Details: Folder Size: 1.24 GB

Large File Check
-------------------------------
Status: OK

History saved successfully!
```

## Summary Output

The project also provides a summary of previous monitoring runs.

```text
================================
      PySentinel Summary
================================

Total Runs: 6
Total Checks: 18
Successful Checks: 16
Failed Checks: 2

Failure Details
-------------------------------
Folder Size Check: 1 failures
Large File Check: 1 failures
```

## What I Learned

While working on this project, I got a chance to practise and understand several Python concepts:

* Creating and working with classes and inheritance.
* Dividing a Python program into multiple files.
* Reading and writing data using JSON.
* Collecting disk and folder information.
* Handling errors during file operations.
* Saving and maintaining previous monitoring results.
* Generating summaries using stored data.

## Conclusion

Working on PySentinel during Week 2 helped me take my Week 1 project a step further. I got a better understanding of Object-Oriented Programming and learned how to organise a Python application into separate modules.

It was a good learning experience, especially in understanding how basic Python concepts can be used to build a practical system monitoring tool.
