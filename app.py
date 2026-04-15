import ast
import operator
import tkinter as tk
from tkinter import ttk


class SafeEvaluator:
    OPS = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.USub: operator.neg,
        ast.UAdd: operator.pos,
    }

    @classmethod
    def evaluate(cls, expression: str) -> float:
        node = ast.parse(expression, mode="eval")
        return cls._eval(node.body)

    @classmethod
    def _eval(cls, node):
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value
        if isinstance(node, ast.UnaryOp) and type(node.op) in cls.OPS:
            return cls.OPS[type(node.op)](cls._eval(node.operand))
        if isinstance(node, ast.BinOp) and type(node.op) in cls.OPS:
            return cls.OPS[type(node.op)](cls._eval(node.left), cls._eval(node.right))
        raise ValueError("지원하지 않는 수식입니다.")


class CalculatorApp:
    BUTTONS = [
        ("C", "clear"),
        ("DEL", "delete"),
        ("(", "("),
        (")", ")"),
        ("7", "7"),
        ("8", "8"),
        ("9", "9"),
        ("/", "/"),
        ("4", "4"),
        ("5", "5"),
        ("6", "6"),
        ("*", "*"),
        ("1", "1"),
        ("2", "2"),
        ("3", "3"),
        ("-", "-"),
        ("0", "0"),
        (".", "."),
        ("=", "equals"),
        ("+", "+"),
    ]

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("340x460")
        self.root.minsize(300, 420)

        self.expression = tk.StringVar()
        self.result = tk.StringVar(value="0")

        self._build_ui()
        self._bind_keys()

    def _build_ui(self) -> None:
        main = ttk.Frame(self.root, padding=16)
        main.pack(fill="both", expand=True)

        ttk.Label(main, text="Calculator", font=("Segoe UI", 18, "bold")).pack(anchor="w")

        display = ttk.Frame(main, padding=(0, 12, 0, 18))
        display.pack(fill="x")

        expression_label = ttk.Label(
            display,
            textvariable=self.expression,
            anchor="e",
            font=("Consolas", 14),
        )
        expression_label.pack(fill="x")

        result_label = ttk.Label(
            display,
            textvariable=self.result,
            anchor="e",
            font=("Consolas", 28, "bold"),
        )
        result_label.pack(fill="x", pady=(8, 0))

        grid = ttk.Frame(main)
        grid.pack(fill="both", expand=True)

        for col in range(4):
            grid.columnconfigure(col, weight=1)
        for row in range(5):
            grid.rowconfigure(row, weight=1)

        style = ttk.Style()
        style.configure("Calc.TButton", font=("Segoe UI", 14), padding=6)

        for index, (label, value) in enumerate(self.BUTTONS):
            row, col = divmod(index, 4)
            button = ttk.Button(
                grid,
                text=label,
                style="Calc.TButton",
                command=lambda current=value: self._on_button(current),
            )
            button.grid(row=row, column=col, sticky="nsew", padx=4, pady=4)

    def _bind_keys(self) -> None:
        self.root.bind("<Key>", self._on_keypress)
        self.root.bind("<Return>", lambda _: self.calculate())
        self.root.bind("<BackSpace>", lambda _: self.delete_last())
        self.root.bind("<Escape>", lambda _: self.clear())

    def _on_button(self, value: str) -> None:
        if value == "clear":
            self.clear()
        elif value == "delete":
            self.delete_last()
        elif value == "equals":
            self.calculate()
        else:
            self.append(value)

    def _on_keypress(self, event: tk.Event) -> None:
        allowed = "0123456789+-*/()."
        if event.char in allowed:
            self.append(event.char)

    def append(self, value: str) -> None:
        self.expression.set(self.expression.get() + value)

    def clear(self) -> None:
        self.expression.set("")
        self.result.set("0")

    def delete_last(self) -> None:
        self.expression.set(self.expression.get()[:-1])

    def calculate(self) -> None:
        expr = self.expression.get().strip()
        if not expr:
            self.result.set("0")
            return

        try:
            value = SafeEvaluator.evaluate(expr)
            if isinstance(value, float) and value.is_integer():
                value = int(value)
            self.result.set(str(value))
        except ZeroDivisionError:
            self.result.set("0으로 나눌 수 없음")
        except Exception:
            self.result.set("오류")


def main() -> None:
    root = tk.Tk()
    app = CalculatorApp(root)
    app.root.mainloop()


if __name__ == "__main__":
    main()
