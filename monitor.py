import os
import shutil
from datetime import datetime

def disk_usage(path):
    usage = shutil.disk_usage(path)

    total = usage.total / (1024 ** 3)
    used = usage.used / (1024 ** 3)
    free = usage.free / (1024 ** 3)

    return total, used, free

def folder_size(path):
    total_size = 0

    for root, folders, files in os.walk(path):
        for name in files:
            file_path = os.path.join(root, name)

            try:
                total_size += os.path.getsize(file_path)

            except (PermissionError, OSError):
                continue

    return total_size

def largest_files(path, n):
    file_list = []

    for root, folders, files in os.walk(path):
        for name in files:
            file_path = os.path.join(root, name)

            try:
                size = os.path.getsize(file_path)
                file_list.append((size, file_path))

            except (PermissionError, OSError):
                continue

    file_list.sort(reverse=True)

    return file_list[:n]

def human_size(num_bytes):

    if num_bytes < 1024:
        return str(round(num_bytes, 2)) + " B"

    elif num_bytes < 1024 ** 2:
        return str(round(num_bytes / 1024, 2)) + " KB"

    elif num_bytes < 1024 ** 3:
        return str(round(num_bytes / (1024 ** 2), 2)) + " MB"

    else:
        return str(round(num_bytes / (1024 ** 3), 2)) + " GB"

print("================================")
print("       PySentinel ")
print("================================")

current_time = datetime.now()
formatted_time = current_time.strftime("%d-%m-%Y %H:%M:%S")

print("Date and Time:", formatted_time)

total, used, free = disk_usage("C:\\")

print("\nDISK INFORMATION")
print("-------------------------------")
print("Total Space:", round(total, 2), "GB")
print("Used Space:", round(used, 2), "GB")
print("Free Space:", round(free, 2), "GB")

folder = input("\nEnter folder path to scan: ")

folder_size_text = "N/A"
status = "INVALID FOLDER"

if os.path.isdir(folder):

    size = folder_size(folder)

    print("\nFOLDER INFORMATION")
    print("-------------------------------")
    print("Folder:", folder)
    print("Folder Size:", human_size(size))

    print("\nTOP 5 LARGEST FILES")
    print("-------------------------------")

    biggest = largest_files(folder, 5)

    if biggest:
        for file_size, filepath in biggest:
            print(filepath, "-", human_size(file_size))
    else:
        print("No files found in this folder.")

    folder_size_text = human_size(size)
    status = "SUCCESS"

else:
    print("\nFolder does not exist!")

log_entry = (
    formatted_time
    + " | Free Space: " + str(round(free, 2)) + " GB"
    + " | Folder Size: " + folder_size_text
    + " | Status: " + status
    + "\n"
)

print("\nLog file location:", os.path.abspath("health_log.txt"))

with open("health_log.txt", "a") as file:
    file.write(log_entry)

print("\nHealth report saved to health_log.txt")

print("\nSystem Health Check Completed!")
print("================================")
