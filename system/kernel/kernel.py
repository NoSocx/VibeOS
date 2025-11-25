import threading

class MemoryManager:
    def __init__(self):
        self.memory = {}

    def allocate(self, process_id, size):
        self.memory[process_id] = bytearray(size)
        print(f"Memory allocated for process {process_id}")

    def deallocate(self, process_id):
        if process_id in self.memory:
            del self.memory[process_id]
            print(f"Memory deallocated for process {process_id}")

class Scheduler:
    def __init__(self):
        self.processes = []

    def add_process(self, process):
        self.processes.append(process)
        print(f"Process {process.name} added to scheduler")

    def run(self):
        print("Scheduler: Running processes...")
        while True:
            for process in self.processes:
                process.execute()

class Process:
    def __init__(self, name):
        self.name = name

    def execute(self):
        print(f"Process {self.name} is running")

class Kernel:
    def __init__(self):
        self.memory_manager = MemoryManager()
        self.scheduler = Scheduler()
        self.running = False

    def start(self):
        print("VibeOS Kernel: Starting...")
        self.running = True
        self.run()

    def run(self):
        # Запуск планировщика в отдельном потоке
        scheduler_thread = threading.Thread(target=self.scheduler.run)
        scheduler_thread.daemon = True  # Поток завершится, когда основной поток завершится
        scheduler_thread.start()

    def create_process(self, name):
        process = Process(name)
        self.scheduler.add_process(process)
        self.memory_manager.allocate(name, 1024)  # Allocate 1KB of memory

    def shutdown(self):
        print("VibeOS Kernel: Shutting down...")
        self.running = False
        for process in self.scheduler.processes:
            self.memory_manager.deallocate(process.name)