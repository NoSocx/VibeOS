import tkinter as tk
from tkinter import scrolledtext
import threading
import queue

class GraphicDisplayDriver:
    def __init__(self, width=800, height=600):
        self.width = width
        self.height = height
        self.root = None
        self.text_area = None
        self.input_field = None
        self.command_queue = queue.Queue()
        self.running = False
        
    def initialize(self):
        """Инициализация графического интерфейса"""
        self.root = tk.Tk()
        self.root.title("VibeOS Graphical Interface")
        self.root.geometry(f"{self.width}x{self.height}")
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        
        # Создаем текстовую область для вывода
        self.text_area = scrolledtext.ScrolledText(
            self.root, 
            wrap=tk.WORD, 
            width=80, 
            height=30,
            state='disabled'
        )
        self.text_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
        
        # Создаем поле ввода команд
        input_frame = tk.Frame(self.root)
        input_frame.pack(padx=10, pady=5, fill=tk.X)
        
        tk.Label(input_frame, text="Command:").pack(side=tk.LEFT)
        
        self.input_field = tk.Entry(input_frame)
        self.input_field.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        self.input_field.bind('<Return>', self.on_enter_pressed)
        
        self.running = True
        
        # Запускаем GUI в отдельном потоке
        self.gui_thread = threading.Thread(target=self._run_gui)
        self.gui_thread.daemon = True
        self.gui_thread.start()
        
        self.print_to_display("Graphic Display Initialized")
        self.print_to_display("VibeOS Graphical Interface Ready")
        self.print_to_display("-" * 40)
        
    def _run_gui(self):
        """Запуск графического интерфейса"""
        self.root.mainloop()
        
    def on_enter_pressed(self, event):
        """Обработка нажатия Enter в поле ввода"""
        command = self.input_field.get()
        if command:
            self.command_queue.put(command)
            self.input_field.delete(0, tk.END)
            
    def get_command(self):
        """Получение команды из очереди"""
        try:
            return self.command_queue.get_nowait()
        except queue.Empty:
            return None
            
    def print_to_display(self, text):
        """Вывод текста на графический дисплей"""
        if self.text_area:
            self.text_area.config(state='normal')
            self.text_area.insert(tk.END, text + "\n")
            self.text_area.config(state='disabled')
            self.text_area.see(tk.END)
            
    def clear_display(self):
        """Очистка графического дисплея"""
        if self.text_area:
            self.text_area.config(state='normal')
            self.text_area.delete(1.0, tk.END)
            self.text_area.config(state='disabled')
            
    def draw(self, text):
        """Отрисовка текста на дисплее"""
        self.print_to_display(text)
        
    def render(self):
        """Рендеринг дисплея"""
        # В графической версии рендеринг происходит автоматически
        pass
        
    def on_closing(self):
        """Обработка закрытия окна"""
        self.running = False
        self.root.quit()
        
    def is_running(self):
        """Проверка, запущен ли графический интерфейс"""
        return self.running
