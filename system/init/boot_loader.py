class BootLoader:
    def __init__(self):
        self.kernel = None

    def load_kernel(self):
        print("BootLoader: Loading kernel...")
        from system.kernel.kernel import Kernel
        self.kernel = Kernel()

    def start_system(self):
        print("BootLoader: Starting system...")
        self.kernel.start()

if __name__ == "__main__":
    boot_loader = BootLoader()
    boot_loader.load_kernel()
    boot_loader.start_system()