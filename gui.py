import tkinter as tk
from tkinter import filedialog
from rf433_audit.pipeline import run_pipeline

def run():
    file = filedialog.askopenfilename()
    if not file:
        return
    run_pipeline(file, 1e6, "resultados")
    status.config(text="Análisis completado")

root = tk.Tk()
root.title("RF433 Audit Tool")

tk.Button(root, text="Seleccionar CSV y ejecutar", command=run).pack(pady=20)
status = tk.Label(root, text="")
status.pack()

root.mainloop()
