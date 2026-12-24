# PySentinel – Automated System Health Monitor

## About the Project

PySentinel is a simple Python-based system monitoring tool that I developed as part of my **SkillMe Python Internship – Week 1**.

The main aim of this project is to check basic system health by collecting disk information and analyzing the files in a selected folder. It also generates a report and saves the results so that previous reports can be viewed later.

## Features

* Shows the total, used, and available disk space.
* Calculates the overall size of a selected folder.
* Finds and displays the top 5 largest files in that folder.
* Converts file sizes into easy-to-understand formats such as KB, MB, and GB.
* Displays the current date and time.
* Automatically saves system reports in `health_log.txt`.
* Keeps previous reports instead of overwriting them every time the program runs.

## Technologies Used

* Python 3 – Main programming language.
* os module – Used to access folders and file information.
* shutil module – Used to collect disk usage details.
* datetime module– Used to display the current date and time.

## How to Run the Project

1. Make sure Python is installed on your computer.
2. Clone or download this repository.
3. Open the project folder in VS Code.
4. Open the terminal.
5. Run the following command:
   python monitor.py

6. Enter the folder path when the program asks you which folder to scan.
7. View the system information and generated health report in the terminal.

## Project Files

* monitor.py – Contains the main Python code.
* health_log.txt – Stores the generated health reports.
* README.md – Provides information about the project.

## Internship Details

Internship:SkillMe Python Internship  
Task: Week 1 – Automated System Health Monitor  
Project Name: PySentinel
