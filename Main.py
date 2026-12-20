# ============================================================
# Submitted By: Ron Haba 212243653 and Matan Sides 315094565
# ============================================================

import tkinter as tk
from tkinter import ttk, messagebox
from tkinter.scrolledtext import ScrolledText
import threading
import socket
import requests
import hashlib
import re
from faker import Faker
from cryptography.fernet import Fernet


def vigenere_decryption_logic(text, key, jump):
    result = ""
    for i, char in enumerate(text):
        shift = (key + (jump * i))
        if char.isupper():
            result += chr((ord(char) - shift - 65) % 26 + 65)
        elif char.islower():
            result += chr((ord(char) - shift - 97) % 26 + 97)
        else:
            result += char
    return result

def calc_subset_sum(nums, i, target_sum, path_string, discovered_sums):
    """ Helper function for solve_mssp_logic() """

    if target_sum == 0:
        discovered_sums.add(path_string.strip())
        return True

    if i >= len(nums):
        return False

    include_branch = calc_subset_sum(nums, i + 1, target_sum - nums[i], path_string + str(nums[i]) + " ", discovered_sums)
    exclude_branch = calc_subset_sum(nums, i + 1, target_sum, path_string, discovered_sums)

    return include_branch or exclude_branch

def solve_mssp_logic(ciphertext, n, m, d):
    try:
        # Divide the sequence into segments based on character slice boundary
        raw_elements = [ciphertext[i:i + d] for i in range(0, len(ciphertext), d)]
        numeric_elements = [int(x) for x in raw_elements if x.strip()]
        
        groups = [numeric_elements[i:i + m] for i in range(0, len(numeric_elements), m)]
        
        if len(groups) < n:
            return f"Data Error: Expected {n} groups, but parsed only {len(groups)} structures."

        max_possible_sum = sum(groups[0])
        
        intersected_sums = None

        for group in groups[:n]:
            current_group_valid_sums = set()
            
            for candidate_sum in range(1, max_possible_sum + 1):
                calc_subset_sum(group, 0, candidate_sum, "", current_group_valid_sums)
            
            discovered_integers = set()
            for paths in current_group_valid_sums:
                actual_sum = sum(map(int, paths.split()))
                discovered_integers.add(actual_sum)

            if intersected_sums is None:
                intersected_sums = discovered_integers
            else:
                intersected_sums &= discovered_integers

        if intersected_sums:
            plaintext_s = min(intersected_sums)
            return f"Success! Recovered Plaintext (s) = {plaintext_s}"
        
        return "Analysis Complete: No shared sum 's' identified across groups"
        
    except Exception as e:
        return f"Algorithm Error: {str(e)}"
    
class SimulationThread(threading.Thread):
    """ Runs simultaneous, isolated network connection tests for DDOS simulation """
    def __init__(self, thread_id, target_ip, port, message, execution_rounds, log_callback):
        threading.Thread.__init__(self)
        self.thread_id = thread_id
        self.target_ip = target_ip
        self.port = port
        self.message = message
        self.execution_rounds = execution_rounds
        self.log_callback = log_callback

    def run(self):
        self.log_callback(f"Starting Thread-{self.thread_id}")
        
        # A round counter value of 0 or a negative integer indicates an infinite runtime stress-test
        is_infinite = self.execution_rounds <= 0
        current_round = 0
        
        while is_infinite or (current_round < self.execution_rounds):
            try:
                # Open standard raw TCP streaming network socket channel
                client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                client_socket.settimeout(1.5)
                
                # Establish connection handshake to the target configuration parameters
                client_socket.connect((self.target_ip, self.port))
                
                # Format and transmit payload
                payload_string = f"Thread-{self.thread_id} Batch-{current_round}: {self.message}"
                client_socket.sendall(payload_string.encode('utf-8'))
                
                client_socket.close()
            except Exception:
                pass
                
            current_round += 1
            
        self.log_callback(f"Exiting Thread-{self.thread_id} after completing routine runs")

class CyberToolkitGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Cyber Research Toolkit")
        self.root.state('zoomed')
        self.root.configure(bg="#0a0a0a")
        self.root.bind_all("<Control-Shift-V>", self.paste_text)
        self.root.bind_all("<Button-2>", self.paste_text)

        header = tk.Frame(root, bg="#111", height=130)
        header.pack(fill="x")
        tk.Label(header, text="CYBER SECURITY COMMAND CENTER", font=("Courier", 28, "bold"), bg="#111", fg="#00ff41").pack(pady=10)
        tk.Label(header, text="Presented By: Ron Haba & Matan Sides", font=("Consolas", 16), bg="#111", fg="#888").pack()

        style = ttk.Style()
        style.theme_use('clam')
        style.configure("TNotebook", background="#0a0a0a", borderwidth=0)
        style.configure("TNotebook.Tab", background="#222", foreground="#bbb", padding=[25, 12], font=("Arial", 13, "bold"))
        style.map("TNotebook.Tab", background=[("selected", "#00ff41")], foreground=[("selected", "black")])

        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill="both", expand=True, padx=20, pady=10)

        self.create_faker_tab()
        self.create_requests_tab()
        self.create_hash_tab()
        self.create_caesar_tab()
        self.create_vigenere_tab()
        self.create_mssp_tab()
        self.create_ddos_tab()

        tk.Label(root, text="SYSTEM DIAGNOSTICS LOG", bg="#0a0a0a", fg="#00ff41", font=("Consolas", 14, "bold")).pack(anchor="w", padx=25)
        self.console = ScrolledText(root, height=12, bg="#000", fg="#33ff33", font=("Consolas", 13), insertbackground="white")
        self.console.pack(fill="x", padx=20, pady=10)

    def log(self, msg, status="INFO"):
        self.console.insert(tk.END, f"[{status}] {msg}\n")
        self.console.see(tk.END)

    def paste_text(self, event):
        try:
            widget = self.root.focus_get()
            if isinstance(widget, tk.Entry):
                widget.delete(0, tk.END)
                widget.insert(tk.INSERT, self.root.clipboard_get())
        except:
            pass

    def add_on_screen_guide(self, parent, text, example):
        guide_frame = tk.Frame(parent, bg="#151515", padx=15, pady=15)
        guide_frame.pack(fill="x", padx=20, pady=10)
        tk.Label(guide_frame, text="RESEARCH METHODOLOGY & GUIDELINES", font=("Arial", 12, "bold"), bg="#151515", fg="#00ff41").pack(anchor="w")
        tk.Label(guide_frame, text=text, font=("Arial", 11), bg="#151515", fg="#aaa", justify="left", wraplength=1150).pack(anchor="w", pady=5)
        tk.Label(guide_frame, text=f"TEST EXAMPLE: {example}", font=("Consolas", 11, "bold"), bg="#151515", fg="#33ff33").pack(anchor="w", pady=5)
        tk.Label(guide_frame, text="* Quick Paste Shortcut: Press [Ctrl + Shift + V] to paste into input fields.", font=("Arial", 10, "italic"), bg="#151515", fg="#777").pack(anchor="w", pady=(5,0))

    def create_faker_tab(self):
        """ Function for 1st instruction - Faker """

        tab = tk.Frame(self.notebook, bg="#111")
        self.notebook.add(tab, text=" 1. Faker ")
        guide_text = "This module utilizes the 'Faker' library to generate high-quality synthetic data for research and testing purposes. It helps developers and security researchers populate databases with realistic names, emails, and addresses without compromising real user privacy. This is essential for testing systems that handle international character sets or RTL (Right-to-Left) languages like Hebrew."
        self.add_on_screen_guide(tab, guide_text, "Select 'Hebrew' to verify RTL string alignment and character encoding.")
        self.f_lang = tk.StringVar(value="English")

        f_frame = tk.Frame(tab, bg="#111")
        f_frame.pack(pady=15)

        for l in ["English", "Italian", "Hebrew", "Japanese"]:
            tk.Radiobutton(f_frame, text=l, variable=self.f_lang, value=l, bg="#111", fg="#00ff41", font=("Arial", 12), selectcolor="black").pack(side="left", padx=20)

        def run():
            loc = {"English": "en_US", "Italian": "it_IT", "Hebrew": "he_IL", "Japanese": "ja_JP"}[self.f_lang.get()]
            fake = Faker(loc)
            addr = fake.address().replace('\n', ', ')
            res = f"NAME: {fake.name()} | EMAIL: {fake.email()} | ADDR: {addr}"
            self.log(f"Faker Generated: {res}")

        tk.Button(tab, text="GENERATE DATA", command=run, bg="#00ff41", fg="black", font=("Arial", 14, "bold"), width=30).pack(pady=30)

    def create_requests_tab(self):
        """ Function for 2nd instruction - Source Scan """

        tab = tk.Frame(self.notebook, bg="#111")
        self.notebook.add(tab, text=" 2. Source Scan ")
        guide_text = "The Source Scan tool performs a live HTTP request to a target URL to fetch its raw HTML source code. It then implements a search algorithm to locate specific keywords or patterns within the code, returning the precise index positions. This is useful for identifying hidden scripts, analyzing page structure, or searching for specific vulnerabilities in the front-end code of a web application."
        self.add_on_screen_guide(tab, guide_text, "Target 'http://google.com' with the keyword 'script' to see where JS tags are located.")
        
        input_frame = tk.Frame(tab, bg="#111")
        input_frame.pack(pady=20)
        tk.Label(input_frame, text="Target URL:", bg="#111", fg="white", font=("Arial", 12)).grid(row=0, column=0, sticky="e", padx=10)

        url_ent = tk.Entry(input_frame, width=60, bg="#222", fg="#00ff41", font=("Arial", 13))
        url_ent.insert(0, "http://google.com")
        url_ent.grid(row=0, column=1, pady=8)

        tk.Label(input_frame, text="Keyword:", bg="#111", fg="white", font=("Arial", 12)).grid(row=1, column=0, sticky="e", padx=10)

        key_ent = tk.Entry(input_frame, width=60, bg="#222", fg="#00ff41", font=("Arial", 13))
        key_ent.insert(0, "script")
        key_ent.grid(row=1, column=1, pady=8)

        def run():
            try:
                headers = {"User-Agent": "Mozilla/5.0"}
                url, keyword = url_ent.get().strip(), key_ent.get().strip()
                if not url: self.log("ERROR: URL cannot be empty.", "ERROR"); return
                if not keyword: self.log("ERROR: Keyword cannot be empty.", "ERROR"); return
                r = requests.get(url, headers=headers, timeout=5)
                
                # Fetch original source code
                raw_source = r.text
                source_lower = raw_source.lower()
                keyword_lower = keyword.lower()
                
                # Print the entire source code
                self.log(f"START OF SOURCE CODE ({url})")
                self.log(raw_source)
                self.log("END OF SOURCE CODE\n")
                
                # Identify keyword indexes
                found = [i for i in range(len(source_lower)) if source_lower.startswith(keyword_lower, i)]
                self.log(f"SCAN COMPLETE\nKeyword '{keyword}' Matches Found: {len(found)}. Index Positions: {found}\n")
            except Exception as e: self.log(f"Error: {e}", "ERROR")

        tk.Button(tab, text="EXECUTE SCAN", command=run, bg="#00ff41", fg="black", font=("Arial", 14, "bold"), width=30).pack(pady=20)

    def create_hash_tab(self):
        """ Function for 3rd instruction - Hashing """

        tab = tk.Frame(self.notebook, bg="#111")
        self.notebook.add(tab, text=" 3. Hashing ")
        guide_text = "This module demonstrates the difference between one-way hashing and symmetric encryption. SHA-256 is used for data integrity, creating a unique digital fingerprint that cannot be reversed. Fernet (AES-based) encryption, however, provides confidentiality by transforming readable text into ciphertext that can only be decrypted back using a specific secure key generated by the system."
        self.add_on_screen_guide(tab, guide_text, "Input a password like 'Secret123' to compare a non-reversible hash vs. encrypted data.")

        ent = tk.Entry(tab, width=60, bg="#222", fg="#00ff41", font=("Arial", 13))
        ent.insert(0, "Secret_Data")
        ent.pack(pady=20)

        mode = tk.StringVar(value="sha256")
        tk.Radiobutton(tab, text="SHA-256 (Hash)", variable=mode, value="sha256", bg="#111", fg="#00ff41", font=("Arial", 12)).pack()
        tk.Radiobutton(tab, text="Fernet (Encryption)", variable=mode, value="fernet", bg="#111", fg="#00ff41", font=("Arial", 12)).pack()

        def run():
            txt = ent.get()
            if mode.get() == "sha256": self.log(f"SHA-256: {hashlib.sha256(txt.encode()).hexdigest()}")
            else:
                k = Fernet.generate_key()
                f = Fernet(k)
                self.log(f"Key: {k.decode()} | Ciphertext: {f.encrypt(txt.encode()).decode()}")

        tk.Button(tab, text="ENCRYPT / HASH DATA", command=run, bg="#00ff41", fg="black", font=("Arial", 14, "bold"), width=30).pack(pady=30)

    def create_caesar_tab(self):
        """ Function for 4th instruction - Caesar Attack """

        tab = tk.Frame(self.notebook, bg="#111")
        self.notebook.add(tab, text=" 4. Caesar Attack ")
        guide_text = "The Caesar Cipher is a classic substitution cipher where each letter is shifted by a fixed number of positions down the alphabet. This tool performs a brute-force attack by systematically trying all 26 possible rotations. By analyzing the output list, a researcher can easily identify the correct shift that reveals the original plain English text from the provided ciphertext."
        self.add_on_screen_guide(tab, guide_text, "Try entering 'EDEB' to see it reveal 'BABY' at shift 03.")

        ent = tk.Entry(tab, width=60, bg="#222", fg="#00ff41", font=("Arial", 13))
        ent.insert(0, "EDEB")
        ent.pack(pady=20)

        def run():
            txt = ent.get()
            if not re.match("^[A-Za-z ]*$", txt): self.log("ERROR: Only English letters (A-Z) allowed.", "ERROR"); return
            for k in range(26): self.log(f"Shift {k:02d}: {vigenere_decryption_logic(txt, k, 0)}")

        tk.Button(tab, text="BRUTE-FORCE CAESAR", command=run, bg="#00ff41", fg="black", font=("Arial", 14, "bold"), width=30).pack(pady=20)

    def create_vigenere_tab(self):
        """ Function for 5th instruction - Vigenere Attack """

        tab = tk.Frame(self.notebook, bg="#111")
        self.notebook.add(tab, text=" 5. Vigenere Attack ")
        guide_text = "The Advanced Vigenere tool tackles more complex ciphers where the shift key changes dynamically based on a 'Jump' interval. Unlike a standard Caesar shift, this algorithm increments the shift value for each character in the sequence. This module attempts to crack the message by iterating through multiple combinations of initial Keys and Jump values to find the hidden patterns."
        self.add_on_screen_guide(tab, guide_text, "Use 'huo' to find the word 'dog' by exploring Key and Jump variations.")

        ent = tk.Entry(tab, width=60, bg="#222", fg="#00ff41", font=("Arial", 13))
        ent.insert(0, "huo")
        ent.pack(pady=20)

        def run():
            txt = ent.get()
            if not re.match("^[A-Za-z ]*$", txt): self.log("ERROR: Only English letters (A-Z) allowed.", "ERROR"); return
            for k in range(6):
                for j in range(6): self.log(f"Key {k}, Jump {j} -> Result: {vigenere_decryption_logic(txt, k, j)}")

        tk.Button(tab, text="CRACK ADVANCED CIPHER", command=run, bg="#00ff41", fg="black", font=("Arial", 14, "bold"), width=30).pack(pady=20)

    def create_mssp_tab(self):
        """ Function for 6th instruction - MSSP Execution """

        tab = tk.Frame(self.notebook, bg="#111")
        self.notebook.add(tab, text=" 6. MSSP ")
        
        guide_text = "The Modular Subset Sum Problem (MSSP) module implements an advanced mathematical recovery algorithm. It is designed to find a shared sum 's' from encrypted numerical groups. By calculating all possible subset sums for each group and finding their intersection, the tool can recover the original hidden value that was used during the encryption process based on modular arithmetic principles."
        self.add_on_screen_guide(tab, guide_text, "Cipher: '55495458205016966826278532461565' with params 4,4,2 often recovers Sum=112.")
        
        input_frame = tk.Frame(tab, bg="#111")
        input_frame.pack(pady=20)
        
        tk.Label(input_frame, text="Ciphertext:", bg="#111", fg="white", font=("Arial", 12)).grid(row=0, column=0, sticky="e", padx=10)
        c_ent = tk.Entry(input_frame, width=60, bg="#222", fg="#00ff41", font=("Arial", 13))
        c_ent.insert(0, "55495458205016966826278532461565")
        c_ent.grid(row=0, column=1, pady=8)
        
        tk.Label(input_frame, text="Params (n,m,d):", bg="#111", fg="white", font=("Arial", 12)).grid(row=1, column=0, sticky="e", padx=10)
        p_ent = tk.Entry(input_frame, width=20, bg="#222", fg="#00ff41", font=("Arial", 13))
        p_ent.insert(0, "4,4,2")
        p_ent.grid(row=1, column=1, pady=8, sticky="w")
        
        def run():
            try:
                cipher_input = c_ent.get().strip()
                if not cipher_input.isdigit(): 
                    self.log("ERROR: Ciphertext must contain digits only.", "ERROR")
                    return
                
                # Unpack and extract formatting parameters n, m, d
                n, m, d = map(int, p_ent.get().split(','))
                
                # Execute decryption
                recovery_result = solve_mssp_logic(cipher_input, n, m, d)
                self.log(recovery_result)
            except Exception as ex: 
                self.log(f"Format Error: Ensure parameters are comma separated integers (n,m,d). Details: {ex}", "ERROR")
                
        tk.Button(tab, text="SOLVE MSSP ALGORITHM", command=run, bg="#00ff41", fg="black", font=("Arial", 14, "bold"), width=30).pack(pady=25)

    def create_ddos_tab(self):
        """ Function for 7th instruction - DDoS Simulation """

        tab = tk.Frame(self.notebook, bg="#111")
        self.notebook.add(tab, text=" 7. DDoS ")
        
        guide_text = "The Distributed Denial of Service (DDoS) Simulator is a stress-testing tool used to evaluate the resilience of a network server. By spawning multiple parallel threads, the toolkit sends a high volume of data packets to a target IP and Port simultaneously. This research module helps administrators understand how their infrastructure behaves under heavy traffic loads and allows them to test firewall configurations."
        self.add_on_screen_guide(tab, guide_text, "Target '127.0.0.1' (your own machine) for safe, local network testing.")
        
        input_frame = tk.Frame(tab, bg="#111")
        input_frame.pack(pady=15)
        
        self.ddos_vars = {}
        fields = [
            ("Target IP", "127.0.0.1"), 
            ("Port", "80"), 
            ("Message", "StressTest"), 
            ("Threads", "10"), 
            ("Rounds", "5")
        ]
        
        # Dynamically build up user input entry fields on screen
        for i, (label_text, default_value) in enumerate(fields):
            tk.Label(input_frame, text=label_text + ":", bg="#111", fg="white", font=("Arial", 12)).grid(row=i, column=0, sticky="e", padx=10, pady=4)
            entry_widget = tk.Entry(input_frame, width=35, bg="#222", fg="#00ff41", font=("Arial", 13))
            entry_widget.insert(0, default_value)
            entry_widget.grid(row=i, column=1, sticky="w", pady=4)
            self.ddos_vars[label_text] = entry_widget
            
        def launch():
            try:
                # Collect parameters safe string representations out of target elements
                ip_target = self.ddos_vars["Target IP"].get().strip()
                port_target = int(self.ddos_vars["Port"].get().strip())
                message_payload = self.ddos_vars["Message"].get()
                thread_count = int(self.ddos_vars["Threads"].get().strip())
                rounds_count = int(self.ddos_vars["Rounds"].get().strip())
                
                if not ip_target or thread_count <= 0:
                    self.log("ERROR: Invalid execution parameters configured.", "ERROR")
                    return
                
                active_workers_list = []
                
                # Loop to instantiate the variable thread instances into the allocation track
                for internal_id in range(1, thread_count + 1):
                    new_worker = SimulationThread(
                        thread_id=internal_id,
                        target_ip=ip_target,
                        port=port_target,
                        message=message_payload,
                        execution_rounds=rounds_count,
                        log_callback=self.log
                    )
                    new_worker.daemon = True
                    active_workers_list.append(new_worker)
                
                # Loop through tracking array to safely wake up concurrent socket actions
                self.log(f"Sequence Engaged: Discharging {len(active_workers_list)} asynchronous system threads...")
                for active_thread in active_workers_list: 
                    active_thread.start()
                    
                self.log("Exiting Main Thread launcher loop. Parallel sockets operating autonomously.")
                
            except Exception as ex: 
                self.log(f"Launch Initialization Failure: Check integer bounds fields configurations. Details: {ex}", "ERROR")
                
        tk.Button(tab, text="LAUNCH STRESS TEST", command=launch, bg="#00ff41", fg="black", font=("Arial", 14, "bold"), width=30).pack(pady=30)

if __name__ == "__main__":
    root = tk.Tk()
    app = CyberToolkitGUI(root)
    root.mainloop()