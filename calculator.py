# calculator.py
import tkinter as tk
from tkinter import font

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Calculator")
        self.root.geometry("400x600")
        self.root.resizable(False, False)
        
        # Initialize variables
        self.total_expression = ""
        self.current_expression = ""
        
        # Create display frame
        self.display_frame = self.create_display_frame()
        
        # Create buttons frame
        self.buttons_frame = self.create_buttons_frame()
        
        # Create display labels
        self.total_label, self.label = self.create_display_labels()
        
        # Create buttons
        self.digits = {
            7: (1, 1), 8: (1, 2), 9: (1, 3),
            4: (2, 1), 5: (2, 2), 6: (2, 3),
            1: (3, 1), 2: (3, 2), 3: (3, 3),
            0: (4, 2), '.': (4, 1)
        }
        self.operations = {"/": "\u00F7", "*": "\u00D7", "-": "-", "+": "+"}
        self.create_digit_buttons()
        self.create_operator_buttons()
        self.create_special_buttons()
        
        # Bind keyboard events
        self.root.bind('<Key>', self.key_press)
        
        # Configure grid
        self.buttons_frame.rowconfigure(0, weight=1)
        for x in range(1, 5):
            self.buttons_frame.rowconfigure(x, weight=1)
            self.buttons_frame.columnconfigure(x, weight=1)
    
    def create_display_frame(self):
        frame = tk.Frame(self.root, height=221)
        frame.pack(expand=True, fill="both")
        return frame
    
    def create_buttons_frame(self):
        frame = tk.Frame(self.root)
        frame.pack(expand=True, fill="both")
        return frame
    
    def create_display_labels(self):
        total_label = tk.Label(
            self.display_frame, 
            text=self.total_expression, 
            anchor=tk.E, 
            bg="#F5F5F5", 
            fg="#666666", 
            padx=24, 
            font=("times new roman", 16)
        )
        total_label.pack(expand=True, fill="both")
        
        label = tk.Label(
            self.display_frame, 
            text=self.current_expression, 
            anchor=tk.E, 
            bg="#F5F5F5", 
            fg="#000000", 
            padx=24, 
            font=("Arial", 40, "bold")
        )
        label.pack(expand=True, fill="both")
        
        return total_label, label
    
    def create_digit_buttons(self):
        for digit, grid_value in self.digits.items():
            button = tk.Button(
                self.buttons_frame, 
                text=str(digit), 
                bg="#FFB2E3", 
                fg="#000000", 
                font=("Arial", 24, "bold"),
                borderwidth=0,
                command=lambda x=digit: self.add_to_expression(x)
            )
            button.grid(row=grid_value[0], column=grid_value[1], sticky=tk.NSEW, padx=2, pady=2)
    
    def create_operator_buttons(self):
        i = 0
        for operator, symbol in self.operations.items():
            button = tk.Button(
                self.buttons_frame, 
                text=symbol, 
                bg="#D78282", 
                fg="#000000", 
                font=("Arial", 20),
                borderwidth=0,
                command=lambda x=operator: self.append_operator(x)
            )
            button.grid(row=i, column=4, sticky=tk.NSEW, padx=2, pady=2)
            i += 1
    
    def create_special_buttons(self):
        # Clear button
        clear_button = tk.Button(
            self.buttons_frame, 
            text="C", 
            bg="#8A89D1", 
            fg="#FFFAFE", 
            font=("times  new roman", 20),
            borderwidth=0,
            command=self.clear
        )
        clear_button.grid(row=0, column=1, sticky=tk.NSEW, padx=2, pady=2)
        
        # Clear entry button
        clear_entry_button = tk.Button(
            self.buttons_frame, 
            text="CE", 
            bg="#A55195", 
            fg="#FBFBFF", 
            font=("times new roman", 20),
            borderwidth=0,
            command=self.clear_entry
        )
        clear_entry_button.grid(row=0, column=2, sticky=tk.NSEW, padx=2, pady=2)
        
        # Equals button
        equals_button = tk.Button(
            self.buttons_frame, 
            text="=", 
            bg="#A3853A", 
            fg="#FFFFFF", 
            font=("Arial", 20),
            borderwidth=0,
            command=self.evaluate
        )
        equals_button.grid(row=4, column=3, columnspan=2, sticky=tk.NSEW, padx=2, pady=2)
        
        # Square button
        square_button = tk.Button(
            self.buttons_frame, 
            text="x\u00B2", 
            bg="#160707", 
            fg="#FEFBFB", 
            font=("Arial", 20),
            borderwidth=0,
            command=self.square
        )
        square_button.grid(row=0, column=3, sticky=tk.NSEW, padx=2, pady=2)
        
        # Square root button
        sqrt_button = tk.Button(
            self.buttons_frame, 
            text="\u221Ax", 
            bg="#83E1E6", 
            fg="#000000", 
            font=("Arial", 20),
            borderwidth=0,
            command=self.square_root
        )
        sqrt_button.grid(row=1, column=0, sticky=tk.NSEW, padx=2, pady=2)
        
        # Parentheses buttons
        open_parenthesis_button = tk.Button(
            self.buttons_frame, 
            text="(", 
            bg="#C5A1A1", 
            fg="#000000", 
            font=("Arial", 20),
            borderwidth=0,
            command=lambda: self.add_to_expression('(')
        )
        open_parenthesis_button.grid(row=2, column=0, sticky=tk.NSEW, padx=2, pady=2)
        
        close_parenthesis_button = tk.Button(
            self.buttons_frame, 
            text=")", 
            bg="#88E6F1", 
            fg="#000000", 
            font=("Arial", 20),
            borderwidth=0,
            command=lambda: self.add_to_expression(')')
        )
        close_parenthesis_button.grid(row=3, column=0, sticky=tk.NSEW, padx=2, pady=2)
        
        # Backspace button
        backspace_button = tk.Button(
            self.buttons_frame, 
            text="⌫", 
            bg="#C7C267", 
            fg="#000000", 
            font=("Arial", 20),
            borderwidth=0,
            command=self.backspace
        )
        backspace_button.grid(row=4, column=0, sticky=tk.NSEW, padx=2, pady=2)
    
    def update_total_label(self):
        expression = self.total_expression
        for operator, symbol in self.operations.items():
            expression = expression.replace(operator, f' {symbol} ')
        self.total_label.config(text=expression)
    
    def update_label(self):
        self.label.config(text=self.current_expression[:16])
    
    def add_to_expression(self, value):
        self.current_expression += str(value)
        self.update_label()
    
    def append_operator(self, operator):
        self.current_expression += operator
        self.total_expression += self.current_expression
        self.current_expression = ""
        self.update_total_label()
        self.update_label()
    
    def clear(self):
        self.current_expression = ""
        self.total_expression = ""
        self.update_label()
        self.update_total_label()
    
    def clear_entry(self):
        self.current_expression = ""
        self.update_label()
    
    def backspace(self):
        self.current_expression = self.current_expression[:-1]
        self.update_label()
    
    def square(self):
        try:
            self.current_expression = str(eval(f"{self.current_expression}**2"))
        except Exception as e:
            self.current_expression = "Error"
        finally:
            self.update_label()
    
    def square_root(self):
        try:
            self.current_expression = str(eval(f"{self.current_expression}**0.5"))
        except Exception as e:
            self.current_expression = "Error"
        finally:
            self.update_label()
    
    def evaluate(self):
        self.total_expression += self.current_expression
        self.update_total_label()
        
        try:
            self.current_expression = str(eval(self.total_expression))
            self.total_expression = ""
        except Exception as e:
            self.current_expression = "Error"
        finally:
            self.update_label()
    
    def key_press(self, event):
        key = event.char
        
        if key in '0123456789':
            self.add_to_expression(key)
        elif key in '+-*/':
            self.append_operator(key)
        elif key == '.':
            self.add_to_expression('.')
        elif key == '\r':  # Enter key
            self.evaluate()
        elif key == '\x08':  # Backspace key
            self.backspace()
        elif key == '\x1b':  # Escape key
            self.clear()

if __name__ == "__main__":
    root = tk.Tk()
    calc = Calculator(root)
    root.mainloop()