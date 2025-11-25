class DisplayDriver:
    def __init__(self):
        self.buffer = []

    def clear(self):
        self.buffer = []
        print("Display cleared")

    def draw(self, text):
        self.buffer.append(text)
        print(f"Display: {text}")

    def render(self):
        print("Rendering display buffer:")
        for line in self.buffer:
            print(line)