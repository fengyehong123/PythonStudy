import tkinter as tk

# 创建主窗口
root = tk.Tk()
root.title("My Python UI")
root.geometry("300x200")

# 添加标签
label = tk.Label(root, text="Hello, World!")
label.pack(pady=20)

# 添加按钮
def on_button_click():
    label.config(text="Button clicked!")

button = tk.Button(root, text="Click me", command=on_button_click)
button.pack(pady=10)

# 启动事件循环
root.mainloop()
