import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import hashlib
import secrets
import string
import os


# ============================================================
# PASSWORD SECURITY TOOL
# ============================================================

class PasswordSecurityTool:

    def __init__(self, root):

        self.root = root

        self.root.title("Password Security Tool")
        self.root.geometry("1050x700")
        self.root.minsize(900, 600)

        self.root.configure(bg="#0f172a")

        self.setup_styles()
        self.create_header()
        self.create_sidebar()
        self.create_main_area()

        self.show_home()


    # ========================================================
    # STYLES
    # ========================================================

    def setup_styles(self):

        style = ttk.Style()

        try:
            style.theme_use("clam")
        except:
            pass

        style.configure(
            "TButton",
            font=("Segoe UI", 11),
            padding=10
        )

        style.configure(
            "Title.TLabel",
            background="#0f172a",
            foreground="white",
            font=("Segoe UI", 24, "bold")
        )

        style.configure(
            "Subtitle.TLabel",
            background="#0f172a",
            foreground="#94a3b8",
            font=("Segoe UI", 11)
        )


    # ========================================================
    # HEADER
    # ========================================================

    def create_header(self):

        header = tk.Frame(
            self.root,
            bg="#0f172a",
            height=90
        )

        header.pack(
            fill="x",
            padx=30,
            pady=(20, 10)
        )

        title = tk.Label(
            header,
            text="PASSWORD SECURITY TOOL",
            bg="#0f172a",
            fg="white",
            font=("Segoe UI", 24, "bold")
        )

        title.pack(anchor="w")

        subtitle = tk.Label(
            header,
            text="Hashing • Salting • Verification • Dictionary Attack Analysis",
            bg="#0f172a",
            fg="#94a3b8",
            font=("Segoe UI", 11)
        )

        subtitle.pack(anchor="w", pady=(5, 0))


    # ========================================================
    # SIDEBAR
    # ========================================================

    def create_sidebar(self):

        self.sidebar = tk.Frame(
            self.root,
            bg="#111827",
            width=230
        )

        self.sidebar.pack(
            side="left",
            fill="y",
            padx=(20, 10),
            pady=(0, 20)
        )

        tk.Label(
            self.sidebar,
            text="OPERATIONS",
            bg="#111827",
            fg="#64748b",
            font=("Segoe UI", 9, "bold")
        ).pack(
            anchor="w",
            padx=20,
            pady=(20, 10)
        )

        buttons = [
            ("Dashboard", self.show_home),
            ("SHA-256 Hash", self.show_hash),
            ("Verify Password", self.show_verify),
            ("Dictionary Attack", self.show_dictionary),
            ("Salted Hash", self.show_salted),
            ("Password Strength", self.show_strength),
            ("Hash Comparison", self.show_comparison)
        ]

        for text, command in buttons:

            button = tk.Button(
                self.sidebar,
                text=text,
                command=command,
                bg="#111827",
                fg="#cbd5e1",
                activebackground="#1e293b",
                activeforeground="white",
                relief="flat",
                bd=0,
                font=("Segoe UI", 10),
                anchor="w",
                padx=20,
                pady=12,
                cursor="hand2"
            )

            button.pack(
                fill="x",
                padx=8,
                pady=2
            )


    # ========================================================
    # MAIN AREA
    # ========================================================

    def create_main_area(self):

        self.main_area = tk.Frame(
            self.root,
            bg="#0f172a"
        )

        self.main_area.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(10, 30),
            pady=(0, 20)
        )


    def clear_main_area(self):

        for widget in self.main_area.winfo_children():
            widget.destroy()


    # ========================================================
    # HELPER FUNCTIONS
    # ========================================================

    def create_page_title(self, title, description):

        tk.Label(
            self.main_area,
            text=title,
            bg="#0f172a",
            fg="white",
            font=("Segoe UI", 20, "bold")
        ).pack(
            anchor="w",
            pady=(10, 5)
        )

        tk.Label(
            self.main_area,
            text=description,
            bg="#0f172a",
            fg="#94a3b8",
            font=("Segoe UI", 10)
        ).pack(
            anchor="w",
            pady=(0, 20)
        )


    def create_card(self):

        card = tk.Frame(
            self.main_area,
            bg="#1e293b",
            padx=25,
            pady=25
        )

        card.pack(
            fill="both",
            expand=True
        )

        return card


    def create_button(self, parent, text, command):

        return tk.Button(
            parent,
            text=text,
            command=command,
            bg="#2563eb",
            fg="white",
            activebackground="#1d4ed8",
            activeforeground="white",
            relief="flat",
            font=("Segoe UI", 11, "bold"),
            padx=20,
            pady=10,
            cursor="hand2"
        )


    # ========================================================
    # HASH FUNCTION
    # ========================================================

    def hash_password(self, password):

        return hashlib.sha256(
            password.encode("utf-8")
        ).hexdigest()


    # ========================================================
    # HOME
    # ========================================================

    def show_home(self):

        self.clear_main_area()

        self.create_page_title(
            "Security Dashboard",
            "Select an operation from the menu."
        )

        container = tk.Frame(
            self.main_area,
            bg="#0f172a"
        )

        container.pack(
            fill="both",
            expand=True
        )

        cards = [
            (
                "SHA-256 Hashing",
                "Generate a cryptographic hash from a password."
            ),
            (
                "Password Verification",
                "Verify passwords by comparing their hashes."
            ),
            (
                "Dictionary Attack",
                "Demonstrate password cracking using a local wordlist."
            ),
            (
                "Salted Hashing",
                "Generate password hashes using random salts."
            ),
            (
                "Password Strength",
                "Analyze password complexity."
            ),
            (
                "Hash Comparison",
                "Demonstrate the avalanche effect."
            )
        ]

        for i, (title, description) in enumerate(cards):

            row = i // 2
            col = i % 2

            card = tk.Frame(
                container,
                bg="#1e293b",
                padx=20,
                pady=20
            )

            card.grid(
                row=row,
                column=col,
                padx=8,
                pady=8,
                sticky="nsew"
            )

            tk.Label(
                card,
                text=title,
                bg="#1e293b",
                fg="white",
                font=("Segoe UI", 13, "bold")
            ).pack(anchor="w")

            tk.Label(
                card,
                text=description,
                bg="#1e293b",
                fg="#94a3b8",
                font=("Segoe UI", 9),
                wraplength=300,
                justify="left"
            ).pack(
                anchor="w",
                pady=(10, 0)
            )

        container.grid_columnconfigure(0, weight=1)
        container.grid_columnconfigure(1, weight=1)


    # ========================================================
    # SHA-256 HASH
    # ========================================================

    def show_hash(self):

        self.clear_main_area()

        self.create_page_title(
            "SHA-256 Password Hashing",
            "Convert a password into a SHA-256 cryptographic hash."
        )

        card = self.create_card()

        tk.Label(
            card,
            text="Enter Password",
            bg="#1e293b",
            fg="#cbd5e1",
            font=("Segoe UI", 10)
        ).pack(anchor="w")

        password_entry = tk.Entry(
            card,
            show="*",
            bg="#334155",
            fg="white",
            insertbackground="white",
            relief="flat",
            font=("Segoe UI", 12)
        )

        password_entry.pack(
            fill="x",
            pady=(8, 20),
            ipady=10
        )

        output = tk.Text(
            card,
            height=5,
            bg="#0f172a",
            fg="#60a5fa",
            insertbackground="white",
            relief="flat",
            font=("Consolas", 10)
        )

        output.pack(
            fill="x",
            pady=20
        )

        def generate_hash():

            password = password_entry.get()

            if not password:
                messagebox.showwarning(
                    "Input Required",
                    "Please enter a password."
                )
                return

            hashed = self.hash_password(password)

            output.delete("1.0", tk.END)

            output.insert(
                tk.END,
                "SHA-256 HASH\n\n" + hashed
            )

        self.create_button(
            card,
            "Generate SHA-256 Hash",
            generate_hash
        ).pack(anchor="w")


    # ========================================================
    # PASSWORD VERIFICATION
    # ========================================================

    def show_verify(self):

        self.clear_main_area()

        self.create_page_title(
            "Password Verification",
            "Compare password hashes instead of plaintext passwords."
        )

        card = self.create_card()

        tk.Label(
            card,
            text="Stored Password",
            bg="#1e293b",
            fg="#cbd5e1"
        ).pack(anchor="w")

        stored_entry = tk.Entry(
            card,
            show="*",
            bg="#334155",
            fg="white",
            insertbackground="white",
            relief="flat"
        )

        stored_entry.pack(
            fill="x",
            pady=(8, 15),
            ipady=10
        )

        tk.Label(
            card,
            text="Password to Verify",
            bg="#1e293b",
            fg="#cbd5e1"
        ).pack(anchor="w")

        verify_entry = tk.Entry(
            card,
            show="*",
            bg="#334155",
            fg="white",
            insertbackground="white",
            relief="flat"
        )

        verify_entry.pack(
            fill="x",
            pady=(8, 20),
            ipady=10
        )

        result = tk.Label(
            card,
            text="",
            bg="#1e293b",
            fg="white",
            font=("Segoe UI", 13, "bold")
        )

        result.pack(pady=20)

        def verify():

            stored = stored_entry.get()
            entered = verify_entry.get()

            if not stored or not entered:

                messagebox.showwarning(
                    "Input Required",
                    "Please enter both passwords."
                )

                return

            stored_hash = self.hash_password(stored)
            entered_hash = self.hash_password(entered)

            if stored_hash == entered_hash:

                result.config(
                    text="✓ PASSWORD VERIFIED",
                    fg="#4ade80"
                )

            else:

                result.config(
                    text="✗ PASSWORD INCORRECT",
                    fg="#f87171"
                )

        self.create_button(
            card,
            "Verify Password",
            verify
        ).pack(anchor="w")


    # ========================================================
    # DICTIONARY ATTACK
    # ========================================================

    def show_dictionary(self):

        self.clear_main_area()

        self.create_page_title(
            "Dictionary Attack Simulation",
            "Test a SHA-256 hash against a local wordlist."
        )

        card = self.create_card()

        tk.Label(
            card,
            text="Target SHA-256 Hash",
            bg="#1e293b",
            fg="#cbd5e1"
        ).pack(anchor="w")

        hash_entry = tk.Entry(
            card,
            bg="#334155",
            fg="white",
            insertbackground="white",
            relief="flat",
            font=("Consolas", 10)
        )

        hash_entry.pack(
            fill="x",
            pady=(8, 15),
            ipady=10
        )

        tk.Label(
            card,
            text="Wordlist File",
            bg="#1e293b",
            fg="#cbd5e1"
        ).pack(anchor="w")

        file_entry = tk.Entry(
            card,
            bg="#334155",
            fg="white",
            insertbackground="white",
            relief="flat"
        )

        file_entry.insert(
            0,
            "wordlist.txt"
        )

        file_entry.pack(
            fill="x",
            pady=(8, 20),
            ipady=10
        )

        output = scrolledtext.ScrolledText(
            card,
            height=10,
            bg="#0f172a",
            fg="#cbd5e1",
            insertbackground="white",
            relief="flat",
            font=("Consolas", 10)
        )

        output.pack(
            fill="both",
            expand=True,
            pady=10
        )

        def attack():

            target_hash = hash_entry.get().strip()
            wordlist = file_entry.get().strip()

            if len(target_hash) != 64:

                messagebox.showerror(
                    "Invalid Hash",
                    "SHA-256 hashes contain 64 hexadecimal characters."
                )

                return

            if not os.path.exists(wordlist):

                messagebox.showerror(
                    "File Not Found",
                    f"Could not find {wordlist}"
                )

                return

            output.delete(
                "1.0",
                tk.END
            )

            attempts = 0
            found = False

            try:

                with open(
                    wordlist,
                    "r",
                    encoding="utf-8"
                ) as file:

                    for line in file:

                        password = line.strip()

                        if not password:
                            continue

                        attempts += 1

                        current_hash = self.hash_password(
                            password
                        )

                        output.insert(
                            tk.END,
                            f"Attempt {attempts}: {password}\n"
                        )

                        output.see(tk.END)

                        self.root.update()

                        if current_hash == target_hash:

                            output.insert(
                                tk.END,
                                "\n✓ PASSWORD FOUND!\n"
                            )

                            output.insert(
                                tk.END,
                                f"Password: {password}\n"
                            )

                            output.insert(
                                tk.END,
                                f"Attempts: {attempts}\n"
                            )

                            found = True
                            break

                if not found:

                    output.insert(
                        tk.END,
                        "\n✗ Password not found.\n"
                    )

                    output.insert(
                        tk.END,
                        f"Total attempts: {attempts}\n"
                    )

            except Exception as error:

                messagebox.showerror(
                    "Error",
                    str(error)
                )

        self.create_button(
            card,
            "Start Dictionary Attack",
            attack
        ).pack(anchor="w", pady=10)


    # ========================================================
    # SALTED HASH
    # ========================================================

    def show_salted(self):

        self.clear_main_area()

        self.create_page_title(
            "Salted Password Hashing",
            "Generate a random salt and combine it with a password."
        )

        card = self.create_card()

        tk.Label(
            card,
            text="Password",
            bg="#1e293b",
            fg="#cbd5e1"
        ).pack(anchor="w")

        password_entry = tk.Entry(
            card,
            show="*",
            bg="#334155",
            fg="white",
            insertbackground="white",
            relief="flat"
        )

        password_entry.pack(
            fill="x",
            pady=(8, 20),
            ipady=10
        )

        output = scrolledtext.ScrolledText(
            card,
            height=10,
            bg="#0f172a",
            fg="#60a5fa",
            insertbackground="white",
            relief="flat",
            font=("Consolas", 10)
        )

        output.pack(
            fill="both",
            expand=True,
            pady=20
        )

        def generate():

            password = password_entry.get()

            if not password:

                messagebox.showwarning(
                    "Input Required",
                    "Please enter a password."
                )

                return

            salt = secrets.token_hex(16)

            combined = salt + password

            hashed = hashlib.sha256(
                combined.encode()
            ).hexdigest()

            output.delete(
                "1.0",
                tk.END
            )

            output.insert(
                tk.END,
                "PASSWORD SECURITY RECORD\n"
                "=========================\n\n"
            )

            output.insert(
                tk.END,
                f"Salt:\n{salt}\n\n"
            )

            output.insert(
                tk.END,
                f"Salted SHA-256 Hash:\n{hashed}\n\n"
            )

            output.insert(
                tk.END,
                "Concept:\n"
                "Password + Salt → SHA-256 → Hash"
            )

        self.create_button(
            card,
            "Generate Salted Hash",
            generate
        ).pack(anchor="w")


    # ========================================================
    # PASSWORD STRENGTH
    # ========================================================

    def show_strength(self):

        self.clear_main_area()

        self.create_page_title(
            "Password Strength Analyzer",
            "Analyze basic password complexity characteristics."
        )

        card = self.create_card()

        tk.Label(
            card,
            text="Enter Password",
            bg="#1e293b",
            fg="#cbd5e1"
        ).pack(anchor="w")

        password_entry = tk.Entry(
            card,
            show="*",
            bg="#334155",
            fg="white",
            insertbackground="white",
            relief="flat",
            font=("Segoe UI", 12)
        )

        password_entry.pack(
            fill="x",
            pady=(8, 20),
            ipady=10
        )

        result = scrolledtext.ScrolledText(
            card,
            height=12,
            bg="#0f172a",
            fg="#cbd5e1",
            insertbackground="white",
            relief="flat",
            font=("Consolas", 10)
        )

        result.pack(
            fill="both",
            expand=True,
            pady=15
        )

        def analyze():

            password = password_entry.get()

            if not password:

                messagebox.showwarning(
                    "Input Required",
                    "Please enter a password."
                )

                return

            score = 0
            suggestions = []

            if len(password) >= 8:
                score += 1
            else:
                suggestions.append(
                    "Use at least 8 characters."
                )

            if len(password) >= 12:
                score += 1

            if any(c.islower() for c in password):
                score += 1
            else:
                suggestions.append(
                    "Add lowercase letters."
                )

            if any(c.isupper() for c in password):
                score += 1
            else:
                suggestions.append(
                    "Add uppercase letters."
                )

            if any(c.isdigit() for c in password):
                score += 1
            else:
                suggestions.append(
                    "Add numbers."
                )

            if any(c in string.punctuation for c in password):
                score += 1
            else:
                suggestions.append(
                    "Add special characters."
                )

            if score <= 2:
                strength = "WEAK"
            elif score <= 4:
                strength = "MEDIUM"
            else:
                strength = "STRONG"

            result.delete(
                "1.0",
                tk.END
            )

            result.insert(
                tk.END,
                "PASSWORD ANALYSIS\n"
                "==================\n\n"
            )

            result.insert(
                tk.END,
                f"Length: {len(password)}\n"
            )

            result.insert(
                tk.END,
                f"Score: {score}/6\n"
            )

            result.insert(
                tk.END,
                f"Strength: {strength}\n\n"
            )

            if suggestions:

                result.insert(
                    tk.END,
                    "RECOMMENDATIONS\n"
                    "----------------\n"
                )

                for suggestion in suggestions:

                    result.insert(
                        tk.END,
                        "• " + suggestion + "\n"
                    )

            else:

                result.insert(
                    tk.END,
                    "✓ Password meets all basic complexity checks."
                )

        self.create_button(
            card,
            "Analyze Password",
            analyze
        ).pack(anchor="w")


    # ========================================================
    # HASH COMPARISON
    # ========================================================

    def show_comparison(self):

        self.clear_main_area()

        self.create_page_title(
            "Hash Comparison",
            "Demonstrate the avalanche effect of cryptographic hashes."
        )

        card = self.create_card()

        tk.Label(
            card,
            text="Password 1",
            bg="#1e293b",
            fg="#cbd5e1"
        ).pack(anchor="w")

        password1 = tk.Entry(
            card,
            bg="#334155",
            fg="white",
            insertbackground="white",
            relief="flat"
        )

        password1.pack(
            fill="x",
            pady=(8, 15),
            ipady=10
        )

        tk.Label(
            card,
            text="Password 2",
            bg="#1e293b",
            fg="#cbd5e1"
        ).pack(anchor="w")

        password2 = tk.Entry(
            card,
            bg="#334155",
            fg="white",
            insertbackground="white",
            relief="flat"
        )

        password2.pack(
            fill="x",
            pady=(8, 20),
            ipady=10
        )

        output = scrolledtext.ScrolledText(
            card,
            height=12,
            bg="#0f172a",
            fg="#cbd5e1",
            insertbackground="white",
            relief="flat",
            font=("Consolas", 10)
        )

        output.pack(
            fill="both",
            expand=True,
            pady=15
        )

        def compare():

            p1 = password1.get()
            p2 = password2.get()

            if not p1 or not p2:

                messagebox.showwarning(
                    "Input Required",
                    "Please enter both passwords."
                )

                return

            hash1 = self.hash_password(p1)
            hash2 = self.hash_password(p2)

            output.delete(
                "1.0",
                tk.END
            )

            output.insert(
                tk.END,
                "HASH COMPARISON\n"
                "================\n\n"
            )

            output.insert(
                tk.END,
                f"Password 1:\n{p1}\n\n"
            )

            output.insert(
                tk.END,
                f"Hash 1:\n{hash1}\n\n"
            )

            output.insert(
                tk.END,
                f"Password 2:\n{p2}\n\n"
            )

            output.insert(
                tk.END,
                f"Hash 2:\n{hash2}\n\n"
            )

            if hash1 == hash2:

                output.insert(
                    tk.END,
                    "✓ Hashes are identical."
                )

            else:

                output.insert(
                    tk.END,
                    "✗ Hashes are completely different.\n\n"
                    "This demonstrates the avalanche effect."
                )

        self.create_button(
            card,
            "Compare Hashes",
            compare
        ).pack(anchor="w")


# ============================================================
# RUN APPLICATION
# ============================================================

if __name__ == "__main__":

    root = tk.Tk()

    app = PasswordSecurityTool(root)

    root.mainloop()