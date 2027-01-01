
import os
import shutil

class Check:
    def __init__(self, name):
        self.name = name

    def run(self):
        return {
            "name": self.name,
            "status": "OK",
            "detail": "Check is ready."
        }

class DiskSpaceCheck(Check):
    def __init__(self, path):
        super().__init__("Disk Space Check")
        self.path = path

    def run(self):
        try:
            usage = shutil.disk_usage(self.path)

            total = usage.total / (1024 ** 3)
            used = usage.used / (1024 ** 3)
            free = usage.free / (1024 ** 3)

            return {
                "name": self.name,
                "status": "OK",
                "detail": (
                    f"Total: {total:.2f} GB, "
                    f"Used: {used:.2f} GB, "
                    f"Free: {free:.2f} GB"
                )
            }

        except OSError:
            return {
                "name": self.name,
                "status": "FAIL",
                "detail": "Unable to access the disk."
            }

class FolderSizeCheck(Check):
    def __init__(self, path):
        super().__init__("Folder Size Check")
        self.path = path

    def run(self):
        if not os.path.isdir(self.path):
            return {
                "name": self.name,
                "status": "FAIL",
                "detail": "Folder does not exist."
            }

        total_size = 0

        for root, folders, files in os.walk(self.path):
            for name in files:
                file_path = os.path.join(root, name)

                try:
                    total_size += os.path.getsize(file_path)
                except (PermissionError, OSError):
                    continue

        size_gb = total_size / (1024 ** 3)

        return {
            "name": self.name,
            "status": "OK",
            "detail": f"Folder Size: {size_gb:.2f} GB"
        }

class LargeFileCheck(Check):
    def __init__(self, path, limit=5, threshold=100):
        super().__init__("Large File Check")
        self.path = path
        self.limit = limit
        self.threshold = threshold

    def run(self):
        if not os.path.isdir(self.path):
            return {
                "name": self.name,
                "status": "FAIL",
                "detail": "Folder does not exist."
            }

        file_list = []

        for root, folders, files in os.walk(self.path):
            for name in files:
                file_path = os.path.join(root, name)

                try:
                    size = os.path.getsize(file_path)
                    size_mb = size / (1024 ** 2)

                    if size_mb >= self.threshold:
                        file_list.append((size, file_path))

                except (PermissionError, OSError):
                    continue

        file_list.sort(reverse=True)

        largest = file_list[:self.limit]

        largest_files_data = []

        for size, filepath in largest:
            size_mb = size / (1024 ** 2)

            largest_files_data.append({
                "file": filepath,
                "size": round(size_mb, 2)
            })

        return {
            "name": self.name,
            "status": "OK",
            "detail": largest_files_data
        }
