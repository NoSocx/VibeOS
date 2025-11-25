# main.py
from boot import boot
from filesystem import FileSystem

def main():
    fs = FileSystem()
    print("Добро пожаловать в мою операционную систему!")
    
    while True:
        command = input("Введите команду (create/read/delete/list/exit): ").strip().lower()
        
        if command == "create":
            name = input("Введите имя файла: ")
            content = input("Введите содержимое файла: ")
            fs.create_file(name, content)
        
        elif command == "read":
            name = input("Введите имя файла для чтения: ")
            print(fs.read_file(name))
        
        elif command == "delete":
            name = input("Введите имя файла для удаления: ")
            fs.delete_file(name)
        
        elif command == "list":
            files = fs.list_files()
            print("Список файлов:", files if files else "Нет файлов.")
        
        elif command == "exit":
            print("Выход из операционной системы.")
            break
        
        else:
            print("Неизвестная команда. Попробуйте снова.")

if __name__ == "__main__":
    boot()