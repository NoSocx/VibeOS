# filesystem.py
import os

class FileSystem:
    def __init__(self):
        self.storage_path = '../storage/vibis/0/'
        os.makedirs(self.storage_path, exist_ok=True)  # Создаем директорию, если она не существует

    def create_file(self, name, content):
        file_path = os.path.join(self.storage_path, name)
        if os.path.exists(file_path):
            print(f"Ошибка: Файл '{name}' уже существует.")
        else:
            with open(file_path, 'w') as file:
                file.write(content)
            print(f"Файл '{name}' создан и сохранен по пути '{file_path}'.")

    def read_file(self, name):
        file_path = os.path.join(self.storage_path, name)
        if os.path.exists(file_path):
            with open(file_path, 'r') as file:
                return file.read()
        return "Ошибка: Файл не найден."

    def delete_file(self, name):
        file_path = os.path.join(self.storage_path, name)
        if os.path.exists(file_path):
            os.remove(file_path)
            print(f"Файл '{name}' удален.")
        else:
            print(f"Ошибка: Файл '{name}' не найден.")

    def list_files(self):
        return os.listdir(self.storage_path)