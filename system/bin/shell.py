import os

class Shell:
    def __init__(self):
        self.running = True
        self.current_dir = "/storage/vibis/0"  # Устанавливаем начальную директорию
        os.makedirs(self.current_dir, exist_ok=True)  # Создаем директорию, если её нет
        os.chdir(self.current_dir)  # Переходим в неё

    def start(self):
        print("VibeOS Shell: Type 'help' for commands.")
        while self.running:
            try:
                command = input(f"{self.current_dir}> ")
                self.execute_command(command)
            except Exception as e:
                print(f"Error: {e}")

    def execute_command(self, command):
        commands = command.split()
        if not commands:
            return

        if commands[0] == "help":
            self.show_help()
        elif commands[0] == "exit":
            self.running = False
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
        elif commands[0] == "shutdown":
            self.shutdown_system()
        else:
            print(f"Unknown command: {commands[0]}")

    def show_help(self):
        print("""Available commands:
  help                 - Show this help message
  exit                 - Exit the shell
  cd <path>            - Change directory
  mkdir <name>         - Create a directory
  touch <name>         - Create a file
  rm <name>            - Remove a file or directory
  read <name>          - Read a file
  write <name>         - Write to a file
  ls                   - List files in the current directory
  create_process <name> - Create a new process
  shutdown             - Shutdown the system
""")

    def change_directory(self, path):
        if not path:
            print("Usage: cd <path>")
            return

        new_dir = os.path.join(self.current_dir, path)
        if os.path.exists(new_dir) and os.path.isdir(new_dir):
            self.current_dir = os.path.abspath(new_dir)
            os.chdir(self.current_dir)
            print(f"Changed directory to {self.current_dir}")
        else:
            print(f"Directory not found: {new_dir}")

    def create_directory(self, name):
        if not name:
            print("Usage: mkdir <name>")
            return

        new_dir = os.path.join(self.current_dir, name)
        os.makedirs(new_dir, exist_ok=True)
        print(f"Directory created: {new_dir}")

    def create_file(self, name):
        if not name:
            print("Usage: touch <name>")
            return

        new_file = os.path.join(self.current_dir, name)
        open(new_file, "a").close()
        print(f"File created: {new_file}")

    def remove_file_or_dir(self, name):
        if not name:
            print("Usage: rm <name>")
            return

        target = os.path.join(self.current_dir, name)
        if os.path.exists(target):
            if os.path.isdir(target):
                os.rmdir(target)
                print(f"Directory removed: {target}")
            else:
                os.remove(target)
                print(f"File removed: {target}")
        else:
            print(f"File or directory not found: {target}")

    def read_file(self, name):
        if not name:
            print("Usage: read <name>")
            return

        file_path = os.path.join(self.current_dir, name)
        if os.path.exists(file_path) and os.path.isfile(file_path):
            with open(file_path, "r") as file:
                print(file.read())
        else:
            print(f"File not found: {file_path}")

    def write_file(self, name):
        if not name:
            print("Usage: write <name>")
            return

        file_path = os.path.join(self.current_dir, name)
        if os.path.exists(file_path) and os.path.isfile(file_path):
            print("Enter text to write (leave an empty line to finish):")
            content = []
            while True:
                try:
                    line = input()
                    if line.strip() == "":  # Завершаем ввод, если строка пустая
                        break
                    content.append(line)
                except KeyboardInterrupt:
                    print("\nInput interrupted. Saving what was written.")
                    break

            with open(file_path, "w") as file:
                file.write("\n".join(content))
            print(f"File updated: {file_path}")
        else:
            print(f"File not found: {file_path}")

    def list_files(self):
        print(f"Contents of {self.current_dir}:")
        for item in os.listdir(self.current_dir):
            print(f" - {item}")

    def create_process(self, name):
        from system.kernel.kernel import Kernel
        kernel = Kernel()
        kernel.create_process(name)

    def shutdown_system(self):
        from system.kernel.kernel import Kernel
        kernel = Kernel()
        kernel.shutdown()
        self.running = False
        print("System is shutting down...")