from system.kernel.kernel import Kernel
from system.bin.shell import Shell

def initialize_system():
    print("VibeOS: Initializing system...")
    kernel = Kernel()
    kernel.start()

    shell = Shell()
    shell.start()

if __name__ == "__main__":
    initialize_system()