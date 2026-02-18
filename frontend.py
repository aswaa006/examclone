import tkinter as tk
from tkinter import ttk
import requests
import os
import threading
import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import keyboard

API_BASE = "http://127.0.0.1:5050"

class QuizFrontend(tk.Tk, FileSystemEventHandler):
    def __init__(self): 
        super().__init__()
        self.title("Quiz Frontend")
        self.geometry("450x350+50+50")
        self.attributes("-topmost", True)
        self.attributes("-alpha", 0.92)
        self.withdraw()  # Start in taskbar
        
        self.current_answer = ""
        self.build_ui()
        
        # Watch answer.txt
        self.observer = Observer()
        self.observer.schedule(self, path=".", recursive=False)
        self.observer.start()
        
        # Hotkeys
        keyboard.add_hotkey('9', self.toggle_visibility)
        keyboard.add_hotkey('0', self.trigger_pipeline)
        
        print("Frontend running (taskbar). Press '9' to toggle, '0' to trigger pipeline.")

    def build_ui(self):
        # Answer header
        answer_frame = tk.Frame(self, bg="black")
        answer_frame.pack(fill="x", padx=10, pady=(10, 0))
        
        tk.Label(answer_frame, text="Answer:", font=("Arial", 12, "bold"), 
                bg="black", fg="lime").pack(anchor="w")
        self.answer_label = tk.Label(answer_frame, text="Waiting...", 
                                   font=("Arial", 16, "bold"), bg="black", fg="lime",
                                   wraplength=420)
        self.answer_label.pack(anchor="w", pady=(0, 5))
        
        # Status bar
        self.status_label = tk.Label(self, text="Ready - Press '0' for pipeline", 
                                   font=("Arial", 10), fg="gray")
        self.status_label.pack(anchor="w", padx=10)
        
        # Log terminal
        log_frame = tk.Frame(self)
        log_frame.pack(fill="both", expand=True, padx=10, pady=(0, 10))
        
        tk.Label(log_frame, text="Pipeline Logs:", font=("Arial", 10, "bold")).pack(anchor="w")
        self.log_text = tk.Text(log_frame, height=8, wrap="word", state="disabled")
        self.log_text.pack(fill="both", expand=True, pady=(5, 0))
        
        # Buttons
        btn_frame = tk.Frame(self)
        btn_frame.pack(fill="x", padx=10, pady=(0, 10))
        
        tk.Button(btn_frame, text="Trigger Pipeline (0)", command=self.trigger_pipeline,
                 bg="blue", fg="white", width=15).pack(side="left")
        tk.Button(btn_frame, text="Minimize (9)", command=self.minimize,
                 bg="gray", fg="white", width=12).pack(side="right")

    def log(self, message):
        """Add to log terminal"""
        self.log_text.config(state="normal")
        self.log_text.insert("end", f"{time.strftime('%H:%M:%S')} | {message}\n")
        self.log_text.see("end")
        self.log_text.config(state="disabled")

    def update_answer(self):
        """Poll answer.txt"""
        if os.path.exists("answer.txt"):
            try:
                with open("answer.txt", "r", encoding="utf-8") as f:
                    answer = f.read().strip()
                if answer != self.current_answer:
                    self.current_answer = answer
                    self.answer_label.config(text=answer)
                    self.log(f"🔥 New answer: {answer}")
            except:
                pass
        self.after(1000, self.update_answer)  # 1s poll

    def toggle_visibility(self):
        if self.winfo_viewable():
            self.withdraw()
        else:
            self.deiconify()

    def minimize(self):
        self.withdraw()

    def trigger_pipeline(self):
        """API trigger + live status"""
        self.log("🚀 Triggering pipeline...")
        self.status_label.config(text="Pipeline running...")
        threading.Thread(target=self.call_api_trigger, daemon=True).start()

    def call_api_trigger(self):
        try:
            resp = requests.post(f"{API_BASE}/api/trigger", timeout=5)
            if resp.status_code == 200:
                self.log("✅ Pipeline started via API")
            else:
                self.log(f"❌ API error: {resp.status_code}")
        except Exception as e:
            self.log(f"❌ API failed: {e}")

    def on_modified(self, event):
        if event.src_path.endswith("answer.txt"):
            self.update_answer()

    def destroy(self):
        self.observer.stop()
        self.observer.join()
        super().destroy()

if __name__ == "__main__":
    app = QuizFrontend()
    app.update_answer()  # Start polling
    app.mainloop()
