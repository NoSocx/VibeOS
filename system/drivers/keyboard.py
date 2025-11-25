class KeyboardDriver:
    def __init__(self):
        self.buffer = ""

    def read_input(self):
        return input("Keyboard input: ")

    def clear_buffer(self):
        self.buffer = ""
        print("Keyboard buffer cleared")