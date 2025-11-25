import os
import time
from system.drivers.graphic_display import GraphicDisplayDriver

class GraphicShell:
    def __init__(self):
        self.running = True
        self.current_dir = "/storage/vibis/0"  # Устанавливаем начальную директорию
        os.makedirs(self.current_dir, exist_ok=True)  # Создаем директорию, если её нет
        os.chdir(self.current_dir)  # Переходим в неё
        
        # Инициализация графического дисплея
        self.display = GraphicDisplayDriver()
        self.display.initialize()
        
        # Ждем инициализации GUI
        time.sleep(1)

    def start(self):
        self.display.print_to_display("VibeOS Graphic Shell: Type commands in the input field")
        self.display.print_to_display("Available commands: help, exit, cd, mkdir, touch, rm, ls, shutdown")
        self.display.print_to_display("-" * 40)
        
        while self.running and self.display.is_running():
            try:
                # Проверяем команды из графического интерфейса
                command = self.display.get_command()
                if command:
                    self.execute_command(command)
                    
                # Небольшая задержка для предотвращения высокой нагрузки CPU
                time.sleep(0.1)
                
            except Exception as e:
                self.display.print_to_display(f"Error: {e}")

    def execute_command(self, command):
        commands = command.split()
        if not commands:
            return

        if commands[0] == "help":
            self.show_help()
        elif commands[0] == "exit":
            self.running = False
            self.display.print_to_display("Exiting shell...")
        elif commands[0] == "cd":
            self.change_directory(commands[1] if len(commands) > 1 else "")
        elif commands[0] == "mkdir":
            self.create_directory(commands[1] if len(commands) > 1 else "")
        elif commands[0] == "touch":
            self.create_file(commands[1] if len(commands) > 1 else "")
        elif commands[0] == "rm":
            self.remove_file_or_dir(commands[1] if len(commands) > 1 else "")
        elif commands[0] == "read":
            self.read_file(commands[1] if len(commands) > 1 else "")
        elif commands[0] == "write":
            self.write_file(commands[1] if len(commands) > 1 else "")
        elif commands[0] == "ls":
            self.list_files()
        elif commands[0] == "create_process":
            self.create_process(commands[1] if len(commands) > 1 else "")
        elif commands[0] == "clear":
            self.display.clear_display()
        elif commands[0] == "shutdown":
            self.shutdown_system()
        else:
            self.display.print_to_display(f"Unknown command: {commands[0]}")

    def show_help(self):
        help_text = """Available commands:
  help                 - Show this help message
  exit                 - Exit the shell
  cd <path>            - Change directory
  mkdir <name>         - Create a directory
  touch <name>         - Create a file
  rm <name>            - Remove a file or directory
  read <name>          - Read a file
  write <name>         - Write to a file
  ls                   - List files in the current directory
  clear                - Clear the display
  create_process <name> - Create a new process
  shutdown             - Shutdown the system
"""
        self.display.print_to_display(help_text)

    def change_directory(self, path):
        if not path:
            self.display.print_to_display("Usage: cd <path>")
            return

        new_dir = os.path.join(self.current_dir, path)
        if os.path.exists(new_dir) and os.path.isdir(new_dir):
            self.current_dir = os.path.abspath(new_dir)
            os.chdir(self.current_dir)
            self.display.print_to_display(f"Changed directory to {self.current_dir}")
        else:
            self.display.print_to_display(f"Directory not found: {new_dir}")

    def create_directory(self, name):
        if not name:
            self.display.print_to_display("Usage: mkdir <name>")
            return

        new_dir = os.path.join(self.current_dir, name)
        os.makedirs(new_dir, exist_ok=True)
        self.display.print_to_display(f"Directory created: {new_dir}")

    def create_file(self, name):
        if not name:
            self.display.print_to_display("Usage: touch <name>")
            return

        new_file = os.path.join(self.current_dir, name)
        open(new_file, "a").close()
        self.display.print_to_display(f"File created: {new_file}")

    def remove_file_or_dir(self, name):
        if not name:
            self.display.print_to_display("Usage: rm <name>")
            return

        target = os.path.join(self.current_dir, name)
        if os.path.exists(target):
            if os.path.isdir(target):
                os.rmdir(target)
                self.display.print_to_display(f"Directory removed: {target}")
            else:
                os.remove(target)
                self.display.print_to_display(f"File removed: {target}")
        else:
            self.display.print_to_display(f"File or directory not found: {target}")

    def read_file(self, name):
        if not name:
            self.display.print_to_display("Usage: read <name>")
            return

        file_path = os.path.join(self.current_dir, name)
        if os.path.exists(file_path) and os.path.isfile(file_path):
            try:
                with open(file_path, "r") as file:
                    content = file.read()
                    self.display.print_to_display(f"Content of {file_path}:")
                    self.display.print_to_display(content)
            except Exception as e:
                self.display.print_to_display(f"Error reading file: {e}")
        else:
            self.display.print_to_display(f"File not found: {file_path}")

    def write_file(self, name):
        if not name:
            self.display.print_to_display("Usage: write <name>")
            return

        file_path = os.path.join(self.current_dir, name)
        if os.path.exists(file_path) and os.path.isfile(file_path):
            self.display.print_to_display(f"Writing to {file_path}. Enter 'END' to finish:")
            # Для простоты реализации, мы не будем реализовывать полноценный ввод текста через GUI
            # В реальной системе здесь был бы полноценный редактор
            self.display.print_to_display("Note: Text writing not fully implemented in this GUI version")
        else:
            self.display.print_to_display(f"File not found: {file_path}")

    def list_files(self):
        self.display.print_to_display(f"Contents of {self.current_dir}:")
        try:
            items = os.listdir(self.current_dir)
            for item in items:
                self.display.print_to_display(f" - {item}")
        except Exception as e:
            self.display.print_to_display(f"Error listing files: {e}")

    def create_process(self, name):
        from system.kernel.kernel import Kernel
        try:
            kernel = Kernel()
            kernel.create_process(name)
            self.display.print_to_display(f"Process {name} created")
        except Exception as e:
            self.display.print_to_display(f"Error creating process: {e}")

    def shutdown_system(self):
        from system.kernel.kernel import Kernel
        try:
            kernel = Kernel()
            kernel.shutdown()
            self.running = False
            self.display.print_to_display("System is shutting down...")
            self.display.print_to_display("You can close this window now")
        except Exception as e:
            self.display.print_to_display(f"Error during shutdown: {e}")
