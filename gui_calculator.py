import tkinter as tk
from tkinter import font

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("GUI Calculator")
        self.root.geometry("400x500")
        self.root.resizable(False, False)
        
        # Create display
        self.display_var = tk.StringVar(value="0")
        self.display = tk.Entry(
            root,
            textvar=self.display_var,
            font=("Arial", 24),
            justify="right",
            bd=2,
            relief=tk.SUNKEN
        )
        self.display.pack(fill=tk.BOTH, padx=10, pady=10, ipady=10)
        
        # Create button frame
        button_frame = tk.Frame(root)
        button_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Define buttons
        buttons = [
            ["C", "DEL", "%", "/"],
            ["7", "8", "9", "*"],
            ["4", "5", "6", "-"],
            ["1", "2", "3", "+"],
            ["0", ".", "=", ""]
        ]
        
        # Create buttons
        for row_idx, row in enumerate(buttons):
            for col_idx, button_text in enumerate(row):
                if button_text == "":
                    continue
                
                button = tk.Button(
                    button_frame,
                    text=button_text,
                    font=("Arial", 18),
                    height=2,
                    command=lambda x=button_text: self.on_button_click(x)
                )
                
                # Color code buttons
                if button_text in ["C", "DEL"]:
                    button.config(bg="#ff6b6b", fg="white")
                elif button_text in ["+", "-", "*", "/", "%", "="]:
                    button.config(bg="#4ecdc4", fg="white")
                else:
                    button.config(bg="#f0f0f0")
                
                button.grid(row=row_idx, column=col_idx, sticky="nsew", padx=5, pady=5)
        
        # Configure grid weights
        for i in range(5):
            button_frame.grid_rowconfigure(i, weight=1)
        for i in range(4):
            button_frame.grid_columnconfigure(i, weight=1)
        
        # Variables for calculation
        self.expression = ""
        self.last_was_operator = False
    
    def on_button_click(self, char):
        current = self.display_var.get()
        
        if char == "C":
            self.display_var.set("0")
            self.expression = ""
            self.last_was_operator = False
        
        elif char == "DEL":
            if len(current) > 1:
                self.display_var.set(current[:-1])
                self.expression = self.expression[:-1]
            else:
                self.display_var.set("0")
                self.expression = ""
            self.last_was_operator = False
        
        elif char == "=":
            try:
                result = eval(self.expression)
                self.display_var.set(str(result))
                self.expression = str(result)
                self.last_was_operator = False
            except:
                self.display_var.set("Error")
                self.expression = ""
        
        elif char in ["+", "-", "*", "/", "%"]:
            if current != "0" and not self.last_was_operator:
                self.expression += char
                self.display_var.set(current + char)
                self.last_was_operator = True
        
        elif char == ".":
            if "." not in current.split("+")[-1].split("-")[-1].split("*")[-1].split("/")[-1]:
                if current == "0":
                    self.display_var.set("0.")
                    self.expression += "."
                else:
                    self.display_var.set(current + char)
                    self.expression += char
        
        else:  # Numbers
            if current == "0":
                self.display_var.set(char)
                self.expression = char
            else:
                self.display_var.set(current + char)
                self.expression += char
            self.last_was_operator = False

if __name__ == "__main__":
    root = tk.Tk()
    calculator = Calculator(root)
    root.mainloop()
