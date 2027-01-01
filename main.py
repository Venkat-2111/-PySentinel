
import json
import sys

from checks import DiskSpaceCheck, FolderSizeCheck, LargeFileCheck
from config import load_config
from history import save_history

def colored_status(status):
    if status == "OK":
        return "\033[92mOK\033[0m"
    else:
        return "\033[91mFAIL\033[0m"

def show_summary():
    try:
        with open("history.json", "r") as file:
            history = json.load(file)

    except FileNotFoundError:
        print("No history found. Run the health checks first.")
        return

    if not history:
        print("History is empty.")
        return

    total_runs = len(history)
    total_checks = 0
    successful_checks = 0
    failed_checks = 0

    failure_counts = {}

    for entry in history:
        for result in entry["results"]:
            total_checks += 1

            if result["status"] == "OK":
                successful_checks += 1
            else:
                failed_checks += 1

                name = result["name"]
                failure_counts[name] = failure_counts.get(name, 0) + 1

    print("\n================================")
    print("       PySentinel Summary")
    print("================================")

    print("Total Runs:", total_runs)
    print("Total Checks:", total_checks)
    print("Successful Checks:", successful_checks)
    print("Failed Checks:", failed_checks)

    print("\nFailure Details")
    print("-------------------------------")

    if failure_counts:
        for name, count in failure_counts.items():
            print(f"{name}: {count} failures")
    else:
        print("No failures recorded!")

def main():
    settings = load_config()

    disk_path = settings["disk_path"]
    folder_path = settings["folders_to_check"][0]
    file_limit = settings["large_file_limit"]
    file_threshold = settings["large_file_threshold_mb"]

    checks = [
        DiskSpaceCheck(disk_path),
        FolderSizeCheck(folder_path),
        LargeFileCheck(folder_path, file_limit, file_threshold)
    ]

    print("\n================================")
    print("       PySentinel")
    print("================================")

    all_results = []

    for check in checks:
        result = check.run()
        all_results.append(result)

        print("\n" + result["name"])
        print("-------------------------------")
        print("Status:", colored_status(result["status"]))
        print("Details:", result["detail"])

    save_history(all_results)


if __name__ == "__main__":
    if "--summary" in sys.argv:
        show_summary()
    else:
        main()
