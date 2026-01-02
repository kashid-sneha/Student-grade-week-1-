import tkinter as tk
from tkinter import messagebox

# ---------- Functions ----------
def calculate():
    try:
        m1 = int(sub1.get())
        m2 = int(sub2.get())
        m3 = int(sub3.get())

        if not all(0 <= m <= 100 for m in (m1, m2, m3)):
            messagebox.showerror("Invalid Input", "Marks should be between 0 and 100")
            return

        total = m1 + m2 + m3
        avg = total / 3

        if avg >= 90:
            grade, color = "A", "green"
        elif avg >= 75:
            grade, color = "B", "blue"
        elif avg >= 60:
            grade, color = "C", "orange"
        elif avg >= 40:
            grade, color = "D", "brown"
        else:
            grade, color = "Fail", "red"

        lbl_total.config(text=f"{total}")
        lbl_avg.config(text=f"{avg:.2f}")
        lbl_grade.config(text=grade, fg=color)

    except ValueError:
        messagebox.showwarning("Input Error", "Please enter valid numeric marks")

def reset():
    sub1.delete(0, tk.END)
    sub2.delete(0, tk.END)
    sub3.delete(0, tk.END)
    lbl_total.config(text="-")
    lbl_avg.config(text="-")
    lbl_grade.config(text="-", fg="black")

# ---------- Main Window ----------
root = tk.Tk()
root.title("Student Grade Calculator")
root.geometry("450x450")
root.configure(bg="#f5d0ea")
root.resizable(False, False)

# ---------- Header ----------
tk.Label(
    root, text="Student Grade Calculator",
    font=("Segoe UI", 18, "bold"),
    bg="#96d2ef"
).pack(pady=15)

# ---------- Card Frame ----------
card = tk.Frame(root, bg="white", bd=2, relief="groove")
card.pack(padx=20, pady=10, fill="both", expand=True)

# ---------- Input Section ----------
tk.Label(card, text="Enter Marks (0 - 100)", bg="white",
         font=("Segoe UI", 12, "bold")).pack(pady=10)

input_frame = tk.Frame(card, bg="white")
input_frame.pack(pady=10)

tk.Label(input_frame, text="Subject 1", bg="white").grid(row=0, column=0, pady=5, padx=10)
tk.Label(input_frame, text="Subject 2", bg="white").grid(row=1, column=0, pady=5, padx=10)
tk.Label(input_frame, text="Subject 3", bg="white").grid(row=2, column=0, pady=5, padx=10)

sub1 = tk.Entry(input_frame, width=15)
sub2 = tk.Entry(input_frame, width=15)
sub3 = tk.Entry(input_frame, width=15)

sub1.grid(row=0, column=1, pady=5)
sub2.grid(row=1, column=1, pady=5)
sub3.grid(row=2, column=1, pady=5)

# ---------- Buttons ----------
btn_frame = tk.Frame(card, bg="white")
btn_frame.pack(pady=15)

tk.Button(btn_frame, text="Calculate",
          command=calculate, bg="#27ae60", fg="white",
          width=12).grid(row=0, column=0, padx=10)

tk.Button(btn_frame, text="Reset",
          command=reset, bg="#c0392b", fg="white",
          width=12).grid(row=0, column=1, padx=10)

# ---------- Result Section ----------
result_frame = tk.Frame(card, bg="white")
result_frame.pack(pady=15)

tk.Label(result_frame, text="Total Marks:", bg="white", font=("Segoe UI", 11)).grid(row=0, column=0, sticky="w", padx=10)
tk.Label(result_frame, text="Average:", bg="white", font=("Segoe UI", 11)).grid(row=1, column=0, sticky="w", padx=10)
tk.Label(result_frame, text="Grade:", bg="white", font=("Segoe UI", 11, "bold")).grid(row=2, column=0, sticky="w", padx=10)

lbl_total = tk.Label(result_frame, text="-", bg="white", font=("Segoe UI", 11))
lbl_avg = tk.Label(result_frame, text="-", bg="white", font=("Segoe UI", 11))
lbl_grade = tk.Label(result_frame, text="-", bg="white", font=("Segoe UI", 12, "bold"))

lbl_total.grid(row=0, column=1, padx=10)
lbl_avg.grid(row=1, column=1, padx=10)
lbl_grade.grid(row=2, column=1, padx=10)

# ---------- Footer ----------
tk.Label(root, text="Developed using Python & Tkinter",
         bg="#d3f19b", font=("Segoe UI", 9)).pack(pady=5)

# ---------- Run ----------
root.mainloop()
