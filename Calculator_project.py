import tkinter as tk

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Rounded Calculator")
        self.root.geometry("360x520")
        self.root.configure(bg="#0F172A")
        self.root.resizable(False, False)

        self.expression = ""

        # ---------------- DISPLAY ----------------
        self.display = tk.Entry(
            root,
            font=("Segoe UI", 34, "bold"),
            bg="#020617",
            fg="#38BDF8",
            bd=0,
            justify="right"
        )
        self.display.insert(0, "0")
        self.display.pack(fill="x", ipadx=10, ipady=18, padx=15, pady=20)

        # ---------------- BUTTON FRAME ----------------
        self.canvas = tk.Canvas(
            root,
            bg="#0F172A",
            highlightthickness=0,
            height=380
        )
        self.canvas.pack(fill="both", expand=True)

        self.draw_buttons()

    # ---------------- DRAW ROUNDED BUTTONS ----------------
    def draw_buttons(self):
        buttons = [
            ["C", "()", "%", "/"],
            ["7", "8", "9", "*"],
            ["4", "5", "6", "-"],
            ["1", "2", "3", "+"],
            ["+/-", "0", ".", "="]
        ]

        size = 65
        gap = 15
        start_x = 20
        start_y = 10

        for r, row in enumerate(buttons):
            for c, text in enumerate(row):
                x = start_x + c * (size + gap)
                y = start_y + r * (size + gap)
                self.create_circle_button(x, y, size, text)

    # ---------------- CREATE CIRCLE BUTTON ----------------
    def create_circle_button(self, x, y, size, text):
        bg, fg = self.get_colors(text)

        circle = self.canvas.create_oval(
            x, y, x + size, y + size,
            fill=bg, outline=""
        )

        label = self.canvas.create_text(
            x + size / 2,
            y + size / 2,
            text=text,
            fill=fg,
            font=("Segoe UI", 18, "bold")
        )

        # Hover animation
        self.canvas.tag_bind(circle, "<Enter>", lambda e: self.canvas.itemconfig(circle, fill=self.lighten(bg)))
        self.canvas.tag_bind(label, "<Enter>", lambda e: self.canvas.itemconfig(circle, fill=self.lighten(bg)))

        self.canvas.tag_bind(circle, "<Leave>", lambda e: self.canvas.itemconfig(circle, fill=bg))
        self.canvas.tag_bind(label, "<Leave>", lambda e: self.canvas.itemconfig(circle, fill=bg))

        # Click
        self.canvas.tag_bind(circle, "<Button-1>", lambda e, t=text: self.on_click(t))
        self.canvas.tag_bind(label, "<Button-1>", lambda e, t=text: self.on_click(t))

    # ---------------- COLORS ----------------
    def get_colors(self, text):
        if text == "=":
            return "#22C55E", "black"
        elif text in "+-*/":
            return "#38BDF8", "black"
        elif text in ("C", "+/-", "%", "()"):
            return "#A78BFA", "black"
        else:
            return "#1E293B", "#E5E7EB"

    def lighten(self, color):
        return "#334155" if color == "#1E293B" else "#60A5FA"

    # ---------------- LOGIC ----------------
    def on_click(self, value):
        if value == "C":
            self.expression = ""
            self.display.delete(0, tk.END)
            self.display.insert(0, "0")

        elif value == "=":
            try:
                result = str(eval(self.expression))
                self.display.delete(0, tk.END)
                self.display.insert(0, result)
                self.expression = result
            except:
                self.display.delete(0, tk.END)
                self.display.insert(0, "Error")
                self.expression = ""

        elif value == "+/-":
            if self.expression.startswith("-"):
                self.expression = self.expression[1:]
            else:
                self.expression = "-" + self.expression

            self.display.delete(0, tk.END)
            self.display.insert(0, self.expression)

        else:
            if self.display.get() == "0":
                self.display.delete(0, tk.END)
            self.expression += value
            self.display.insert(tk.END, value)


# ---------------- RUN ----------------
root = tk.Tk()
Calculator(root)
root.mainloop()
