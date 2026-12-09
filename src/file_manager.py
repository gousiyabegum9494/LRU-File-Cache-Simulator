import os


class FileManager:
    def __init__(self, folder_path):
        self.folder_path = folder_path

    def read_file(self, filename):
        file_path = os.path.join(self.folder_path, filename)

        if not os.path.exists(file_path):
            return None

        with open(file_path, "r") as file:
            return file.read()

    def write_file(self, filename, content):
        file_path = os.path.join(self.folder_path, filename)

        with open(file_path, "w") as file:
            file.write(content)

        return True

    def file_exists(self, filename):
        file_path = os.path.join(self.folder_path, filename)

        return os.path.exists(file_path)