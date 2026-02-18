#!/usr/bin/env python3
"""
app.py - Master Pipeline Launcher
Runs API server + Frontend with activation + encoding safety
"""

import subprocess
import sys
import signal
import time
import os
from pathlib import Path
import uuid
import hashlib
from multiprocessing import freeze_support   # IMPORTANT FOR EXE

# ================= LICENSE SETTINGS =================

SECRET = "EXAMCRACK_SECRET_2026"
LICENSE_FILE = os.path.join(os.getenv("APPDATA"), "exam_license.dat")

def get_machine_id():
    return str(uuid.getnode())

def generate_key(machine_id):
    return hashlib.sha256((machine_id + SECRET).encode()).hexdigest()[:16]

def activate_app(user_key):
    try:
        real_key = generate_key(get_machine_id())
        if user_key == real_key:
            expiry = time.time() + 2 * 86400  # 2 days
            with open(LICENSE_FILE, "w") as f:
                f.write(str(expiry))
            return True
    except:
        pass
    return False

def check_license():
    try:
        if not os.path.exists(LICENSE_FILE):
            return False
        with open(LICENSE_FILE, "r") as f:
            expiry = float(f.read())
        return time.time() < expiry
    except:
        return False

# ================= PATH + PYTHON EXEC FIX =================

if getattr(sys, 'frozen', False):
    BASE_DIR = Path(sys.executable).parent   # NOT sys._MEIPASS
    PYTHON_EXEC = sys.executable
else:
    BASE_DIR = Path(__file__).parent
    PYTHON_EXEC = sys.executable


API_SCRIPT = BASE_DIR / "api.py"
FRONTEND_SCRIPT = BASE_DIR / "frontend.py"

# ================= PIPELINE =================

class PipelineLauncher:
    def __init__(self):
        self.api_process = None
        self.frontend_process = None
        self.running = False

    def log(self, message):
        timestamp = time.strftime('%H:%M:%S')
        print(f"[{timestamp}] {message}")

    def start_api(self):
        self.api_process = subprocess.Popen(
            [PYTHON_EXEC, str(API_SCRIPT)],
            cwd=str(BASE_DIR)
        )
        self.log("API Server started")

    def start_frontend(self):
        self.frontend_process = subprocess.Popen(
            [PYTHON_EXEC, str(FRONTEND_SCRIPT)],
            cwd=str(BASE_DIR)
        )
        self.log("Frontend started")

    def signal_handler(self, sig, frame):
        self.log("Shutting down...")
        self.stop_all()
        sys.exit(0)

    def stop_all(self):
        self.running = False
        if self.api_process:
            self.api_process.terminate()
        if self.frontend_process:
            self.frontend_process.terminate()
        self.log("Pipeline stopped")

    def run(self):
        print("=" * 50)
        print("QUIZ PIPELINE LAUNCHER")
        print("=" * 50)

        self.running = True
        signal.signal(signal.SIGINT, self.signal_handler)

        self.start_api()
        time.sleep(2)
        self.start_frontend()

        try:
            while self.running:
                time.sleep(1)
        finally:
            self.stop_all()

# ================= ACTIVATION WINDOW =================

def show_activation():
    import tkinter as tk
    from tkinter import messagebox

    win = tk.Tk()
    win.title("Activate Software")
    win.geometry("350x200")

    tk.Label(win, text="Machine ID:").pack()
    tk.Label(win, text=get_machine_id(), fg="blue").pack()

    entry = tk.Entry(win)
    entry.pack(pady=10)

    def submit():
        key = entry.get().strip()

        if activate_app(key):
            messagebox.showinfo("Success", "Activated for 2 days!")
            win.destroy()
        else:
            messagebox.showerror("Error", "Invalid Key")

    tk.Button(win, text="Activate", command=submit).pack()
    win.mainloop()

# ================= MAIN =================

if __name__ == "__main__":
    freeze_support()  # REQUIRED FOR WINDOWS EXE

    if not check_license():
        show_activation()

    if check_license():
        launcher = PipelineLauncher()
        launcher.run()
    else:
        print("License required.")
        time.sleep(3)

input("Press Enter to exit...")
