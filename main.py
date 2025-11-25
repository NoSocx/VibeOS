from system.init.boot_loader import BootLoader
from system.bin.shell import Shell
#from system.bin.graphic_shell import GraphicShell

if __name__ == "__main__":
    # Загрузка системы
    boot_loader = BootLoader()
    boot_loader.load_kernel()
    boot_loader.start_system()

    # Запуск командной строки
    #shell = GraphicShell()
    shell = Shell()
    shell.start()
