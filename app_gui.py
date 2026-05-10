# --------------------------------------------------------------------------
# Project:     AES-RSA Hybrid Encryption System
# Author:      Mariam Ashraf
# Faculty:     Engineering - Capital University (Formerly Helwan)
# Date:        May 2026
# File:        app_gui.py
# Description: Main Graphical User Interface (GUI) built with Tkinter. 
#              Handles user interactions, file selection, and real-time logging.
# --------------------------------------------------------------------------

import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import base64
import os
import time
from encryption_engine import CryptoEngine
from data_manager import create_sample_data

class CryptoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Hybrid Cryptography System")
        self.root.geometry("900x650") 
        
        self.navy_bg = "#0b111b"      
        self.btn_color = "#334155"    
        self.btn_hover = "#475569"    
        self.card_border = "#1e293b"  
        
        self.root.configure(bg=self.navy_bg)
        
        self.engine = CryptoEngine()
        self.encrypted_data_store = None
        self.selected_file_path = ""

        self.style = ttk.Style()
        self.style.theme_use('clam')
        self.create_widgets()

    def create_widgets(self):
        header = tk.Frame(self.root, bg=self.navy_bg, height=80)
        header.pack(fill="x")
        tk.Label(header, text="🛡️ AES-RSA Hybrid Encryption System", font=("Segoe UI", 20, "bold"), 
                 fg="white", bg=self.navy_bg).pack(pady=25)

        container = tk.Frame(self.root, bg=self.navy_bg, padx=30, pady=10)
        container.pack(fill="both", expand=True)

        btn_frame = tk.Frame(container, bg=self.navy_bg)
        btn_frame.pack(side="top", fill="x", pady=10)
        
        for i in range(4):
            btn_frame.grid_columnconfigure(i, weight=1)

        def on_enter(e):
            e.widget['background'] = self.btn_hover

        def on_leave(e):
            e.widget['background'] = self.btn_color

        def create_btn(parent, text, cmd):
            btn = tk.Button(parent, text=text, command=cmd, bg=self.btn_color, 
                             fg="white", font=("Segoe UI", 9, "bold"), 
                             activeforeground="white",
                             activebackground=self.btn_hover, relief="flat", 
                             padx=10, pady=12, cursor="hand2")
            btn.bind("<Enter>", on_enter)
            btn.bind("<Leave>", on_leave)
            return btn

        create_btn(btn_frame, "Create Sample Student Data", self.generate_data_file).grid(row=0, column=0, sticky="ew", padx=10)
        create_btn(btn_frame, "Select JSON File to Encrypt", self.select_file).grid(row=0, column=1, sticky="ew", padx=10)
        create_btn(btn_frame, "Encrypt File (Hybrid)", self.encrypt_action).grid(row=0, column=2, sticky="ew", padx=10)
        create_btn(btn_frame, "Decrypt & Verify Integrity", self.decrypt_action).grid(row=0, column=3, sticky="ew", padx=10)
        
        self.file_label = tk.Label(container, text="No file selected", fg="#94a3b8", 
                                   bg=self.navy_bg, font=("Segoe UI", 10, "italic"))
        self.file_label.pack(pady=20)

        tk.Label(container, text="SYSTEM PROCESS LOG", font=("Segoe UI", 9, "bold"), 
                 fg="white", bg=self.navy_bg).pack(anchor="w", padx=2)
        
        log_container = tk.Frame(container, bg=self.card_border, padx=1, pady=1)
        log_container.pack(fill="both", expand=True, pady=5)

        self.log_text = tk.Text(log_container, height=15, bg="#0f172a", fg="white", 
                                font=("Consolas", 10), padx=15, pady=15, 
                                relief="flat", insertbackground="white")
        self.log_text.pack(fill="both", expand=True)

    def generate_data_file(self):
        create_sample_data()
        path = os.path.abspath('students.json')
        self.log_text.insert(tk.END, f"[System]: Generated data at: {path}\n")
        messagebox.showinfo("Success", "students.json created!")

    def select_file(self):
        self.selected_file_path = filedialog.askopenfilename(filetypes=[("JSON files", "*.json")])
        if self.selected_file_path:
            filename = os.path.basename(self.selected_file_path)
            self.file_label.config(text=f"Selected: {filename}", fg="white")
            self.log_text.insert(tk.END, f"[System]: Loaded: {self.selected_file_path}\n")

    def encrypt_action(self):
        if not self.selected_file_path:
            messagebox.showwarning("Warning", "Please select a file first!")
            return

        with open(self.selected_file_path, "rb") as f:
            data = f.read()

        original_hash = self.engine.get_file_hash(self.selected_file_path)
        self.log_text.insert(tk.END, f"\n[Encryption] Original SHA-256: {original_hash}\n")

        self.encrypted_data_store = self.engine.hybrid_encrypt(data)
        
        exec_time = self.encrypted_data_store['time']
        b64_cipher = base64.b64encode(self.encrypted_data_store["ciphertext"]).decode()
        
        self.log_text.insert(tk.END, f"Status: AES-256-GCM + RSA-2048 Secure\n")
        self.log_text.insert(tk.END, f"Time: {exec_time:.5f} sec\n")
        self.log_text.insert(tk.END, f"Ciphertext Preview: {b64_cipher[:50]}...\n")
        
        messagebox.showinfo("Success", "Hybrid Encryption Complete!")

    def decrypt_action(self):
        if not self.encrypted_data_store:
            messagebox.showwarning("Warning", "Nothing to decrypt!")
            return
        
        start_time = time.time()
        decrypted_raw = self.engine.hybrid_decrypt(self.encrypted_data_store)
        exec_time = time.time() - start_time
        
        output_name = "decrypted_students.json"
        with open(output_name, "wb") as f:
            f.write(decrypted_raw)

        full_path = os.path.abspath(output_name)
        new_hash = self.engine.get_file_hash(output_name)
        
        self.log_text.insert(tk.END, f"\n[Decryption Process]\n")
        self.log_text.insert(tk.END, f"Time: {exec_time:.5f} sec\n")
        self.log_text.insert(tk.END, f"File saved at: {full_path}\n")
        self.log_text.insert(tk.END, f"Decrypted Hash: {new_hash}\n")
        
        if self.engine.get_file_hash(self.selected_file_path) == new_hash:
            self.log_text.insert(tk.END, "STATUS: INTEGRITY VERIFIED \n")
            messagebox.showinfo("Success", f"Verified! Saved to:\n{full_path}")
        else:
            self.log_text.insert(tk.END, "STATUS: VERIFICATION FAILED \n")

if __name__ == "__main__":
    root = tk.Tk()
    app = CryptoApp(root)
    root.mainloop()

