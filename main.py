import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

from database import (
    initialize_database, save_record, get_all_records,
    search_records, delete_record, delete_all_records
)
from detector import analyze_news

BG = "#F3F6FB"
NAVY = "#14243A"
BLUE = "#2563EB"
WHITE = "#FFFFFF"
TEXT = "#172033"
MUTED = "#64748B"
GREEN = "#15803D"
RED = "#B91C1C"
YELLOW = "#A16207"

class FakeNewsDetectorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Fake News Detector")
        self.root.geometry("1100x700")
        self.root.minsize(900, 600)
        self.root.configure(bg=BG)
        initialize_database()
        self.current_page = None
        self.build_layout()
        self.show_dashboard()

    def build_layout(self):
        self.sidebar = tk.Frame(self.root, bg=NAVY, width=220)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        tk.Label(self.sidebar, text="FAKE NEWS", bg=NAVY, fg=WHITE,
                 font=("Segoe UI", 19, "bold")).pack(anchor="w", padx=22, pady=(28, 0))
        tk.Label(self.sidebar, text="DETECTOR", bg=NAVY, fg="#93C5FD",
                 font=("Segoe UI", 12, "bold")).pack(anchor="w", padx=23, pady=(0, 28))

        self.nav_button("Dashboard", self.show_dashboard)
        self.nav_button("Analyze News", self.show_analyze)
        self.nav_button("History", self.show_history)
        self.nav_button("About Project", self.show_about)

        tk.Label(self.sidebar, text="Python  |  Tkinter  |  SQLite",
                 bg=NAVY, fg="#CBD5E1", font=("Segoe UI", 8),
                 wraplength=175).pack(side="bottom", padx=15, pady=20)

        self.main_area = tk.Frame(self.root, bg=BG)
        self.main_area.pack(side="right", fill="both", expand=True)

    def nav_button(self, text, command):
        tk.Button(self.sidebar, text="  " + text, command=command,
                  bg=NAVY, fg=WHITE, activebackground="#263B59",
                  activeforeground=WHITE, relief="flat", bd=0,
                  anchor="w", padx=18, pady=13,
                  font=("Segoe UI", 11), cursor="hand2").pack(fill="x", padx=10, pady=3)

    def clear_page(self):
        for widget in self.main_area.winfo_children():
            widget.destroy()

    def page_title(self, title, subtitle=""):
        tk.Label(self.main_area, text=title, bg=BG, fg=TEXT,
                 font=("Segoe UI", 23, "bold")).pack(anchor="w", padx=30, pady=(25, 2))
        if subtitle:
            tk.Label(self.main_area, text=subtitle, bg=BG, fg=MUTED,
                     font=("Segoe UI", 10)).pack(anchor="w", padx=32, pady=(0, 18))

    def card(self, parent, padx=22, pady=20):
        frame = tk.Frame(parent, bg=WHITE, highlightbackground="#E2E8F0",
                         highlightthickness=1)
        frame.pack(fill="x", padx=30, pady=10)
        return frame

    def show_dashboard(self):
        self.clear_page()
        self.page_title("Dashboard", "Welcome to the Fake News Detector")
        records = get_all_records()
        total = len(records)
        fake = sum(1 for r in records if r[2] == "Potentially Fake")
        reliable = sum(1 for r in records if r[2] == "Looks More Reliable")

        stats = tk.Frame(self.main_area, bg=BG)
        stats.pack(fill="x", padx=20, pady=8)
        for label, value, color in [
            ("Total Analyses", total, BLUE),
            ("Potentially Fake", fake, RED),
            ("Looks More Reliable", reliable, GREEN)
        ]:
            box = tk.Frame(stats, bg=WHITE, highlightbackground="#E2E8F0", highlightthickness=1)
            box.pack(side="left", expand=True, fill="x", padx=10, ipady=16)
            tk.Label(box, text=label, bg=WHITE, fg=MUTED,
                     font=("Segoe UI", 10)).pack(anchor="w", padx=18, pady=(12, 3))
            tk.Label(box, text=str(value), bg=WHITE, fg=color,
                     font=("Segoe UI", 24, "bold")).pack(anchor="w", padx=18, pady=(0, 10))

        intro = self.card(self.main_area)
        tk.Label(intro, text="Check a news story before sharing it",
                 bg=WHITE, fg=TEXT, font=("Segoe UI", 16, "bold")).pack(anchor="w", padx=22, pady=(18, 5))
        tk.Label(intro, text="Enter a headline and article text to receive an initial rule-based assessment.",
                 bg=WHITE, fg=MUTED, font=("Segoe UI", 10), wraplength=700,
                 justify="left").pack(anchor="w", padx=22, pady=(0, 14))
        tk.Button(intro, text="Analyze News", command=self.show_analyze,
                  bg=BLUE, fg=WHITE, activebackground="#1D4ED8",
                  relief="flat", padx=20, pady=10,
                  font=("Segoe UI", 10, "bold"), cursor="hand2").pack(anchor="w", padx=22, pady=(0, 20))

        note = self.card(self.main_area)
        tk.Label(note, text="Important note", bg=WHITE, fg=YELLOW,
                 font=("Segoe UI", 12, "bold")).pack(anchor="w", padx=22, pady=(16, 5))
        tk.Label(note, text="This is an educational prototype. It uses predefined text patterns, not a verified fact-checking service. Always confirm important claims with trusted sources.",
                 bg=WHITE, fg=MUTED, font=("Segoe UI", 10), wraplength=720,
                 justify="left").pack(anchor="w", padx=22, pady=(0, 18))

    def show_analyze(self):
        self.clear_page()
        self.page_title("Analyze News", "Enter the news details below")
        form = self.card(self.main_area)
        tk.Label(form, text="News headline", bg=WHITE, fg=TEXT,
                 font=("Segoe UI", 10, "bold")).pack(anchor="w", padx=22, pady=(18, 6))
        self.headline_entry = tk.Entry(form, font=("Segoe UI", 11), relief="solid", bd=1)
        self.headline_entry.pack(fill="x", padx=22, ipady=8)

        tk.Label(form, text="News content / article", bg=WHITE, fg=TEXT,
                 font=("Segoe UI", 10, "bold")).pack(anchor="w", padx=22, pady=(16, 6))
        self.content_text = tk.Text(form, height=9, font=("Segoe UI", 10),
                                    wrap="word", relief="solid", bd=1)
        self.content_text.pack(fill="x", padx=22)

        buttons = tk.Frame(form, bg=WHITE)
        buttons.pack(anchor="w", padx=22, pady=15)
        tk.Button(buttons, text="Analyze News", command=self.run_analysis,
                  bg=BLUE, fg=WHITE, relief="flat", padx=18, pady=9,
                  font=("Segoe UI", 10, "bold"), cursor="hand2").pack(side="left", padx=(0, 8))
        tk.Button(buttons, text="Clear", command=self.clear_inputs,
                  bg="#E2E8F0", fg=TEXT, relief="flat", padx=18, pady=9,
                  font=("Segoe UI", 10), cursor="hand2").pack(side="left")

        self.result_frame = tk.Frame(self.main_area, bg=BG)
        self.result_frame.pack(fill="x", padx=30, pady=5)

    def clear_inputs(self):
        self.headline_entry.delete(0, "end")
        self.content_text.delete("1.0", "end")
        for widget in self.result_frame.winfo_children():
            widget.destroy()

    def run_analysis(self):
        headline = self.headline_entry.get().strip()
        content = self.content_text.get("1.0", "end").strip()
        if not headline and not content:
            messagebox.showwarning("Missing input", "Please enter a headline or news content.")
            return

        result = analyze_news(headline, content)
        now = datetime.now()
        save_record(headline or "(No headline)", content, result["result"],
                    now.strftime("%Y-%m-%d"), now.strftime("%H:%M:%S"))

        for widget in self.result_frame.winfo_children():
            widget.destroy()

        colour = RED if result["result"] == "Potentially Fake" else (
            GREEN if result["result"] == "Looks More Reliable" else YELLOW)
        panel = tk.Frame(self.result_frame, bg=WHITE, highlightbackground="#E2E8F0", highlightthickness=1)
        panel.pack(fill="x")
        tk.Label(panel, text="Analysis Result", bg=WHITE, fg=MUTED,
                 font=("Segoe UI", 10)).pack(anchor="w", padx=20, pady=(14, 2))
        tk.Label(panel, text=result["result"], bg=WHITE, fg=colour,
                 font=("Segoe UI", 19, "bold")).pack(anchor="w", padx=20, pady=2)
        tk.Label(panel, text=result["reason"], bg=WHITE, fg=TEXT,
                 font=("Segoe UI", 10), wraplength=750, justify="left").pack(anchor="w", padx=20, pady=(5, 14))
        tk.Label(panel, text="This result is only an initial indication, not proof.",
                 bg=WHITE, fg=MUTED, font=("Segoe UI", 9, "italic")).pack(anchor="w", padx=20, pady=(0, 14))
        messagebox.showinfo("Saved", "Analysis result has been saved in the database.")

    def show_history(self):
        self.clear_page()
        self.page_title("News History", "View, search and delete previously analysed records")
        top = tk.Frame(self.main_area, bg=BG)
        top.pack(fill="x", padx=30, pady=5)
        self.search_entry = tk.Entry(top, font=("Segoe UI", 10), relief="solid", bd=1)
        self.search_entry.pack(side="left", fill="x", expand=True, ipady=7)
        self.search_entry.insert(0, "Search headline, content or result...")
        tk.Button(top, text="Search", command=self.search_history, bg=BLUE, fg=WHITE,
                  relief="flat", padx=16, pady=8).pack(side="left", padx=8)
        tk.Button(top, text="Show All", command=self.refresh_history, bg="#E2E8F0",
                  fg=TEXT, relief="flat", padx=16, pady=8).pack(side="left")

        table_frame = tk.Frame(self.main_area, bg=WHITE)
        table_frame.pack(fill="both", expand=True, padx=30, pady=12)
        columns = ("id", "headline", "prediction", "date", "time")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings")
        headings = {"id":"ID", "headline":"Headline", "prediction":"Prediction", "date":"Date", "time":"Time"}
        widths = {"id":50, "headline":360, "prediction":180, "date":110, "time":100}
        for col in columns:
            self.tree.heading(col, text=headings[col])
            self.tree.column(col, width=widths[col], anchor="w")
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        self.tree.pack(side="left", fill="both", expand=True, padx=(10, 0), pady=10)
        scrollbar.pack(side="right", fill="y", padx=(0, 10), pady=10)

        actions = tk.Frame(self.main_area, bg=BG)
        actions.pack(anchor="e", padx=30, pady=(0, 15))
        tk.Button(actions, text="Delete Selected", command=self.remove_selected,
                  bg=RED, fg=WHITE, relief="flat", padx=14, pady=8).pack(side="left", padx=5)
        tk.Button(actions, text="Delete All", command=self.remove_all,
                  bg="#7F1D1D", fg=WHITE, relief="flat", padx=14, pady=8).pack(side="left", padx=5)
        self.refresh_history()

    def fill_table(self, rows):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for row in rows:
            self.tree.insert("", "end", values=row)

    def refresh_history(self):
        if hasattr(self, "tree") and self.tree.winfo_exists():
            self.fill_table(get_all_records())

    def search_history(self):
        keyword = self.search_entry.get().strip()
        if keyword == "Search headline, content or result...":
            keyword = ""
        self.fill_table(search_records(keyword))

    def remove_selected(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Select record", "Please select a record first.")
            return
        record_id = self.tree.item(selected[0], "values")[0]
        if messagebox.askyesno("Confirm", "Delete the selected record?"):
            delete_record(record_id)
            self.refresh_history()

    def remove_all(self):
        if messagebox.askyesno("Confirm", "Delete all history records?"):
            delete_all_records()
            self.refresh_history()

    def show_about(self):
        self.clear_page()
        self.page_title("About Project", "Project information")
        panel = self.card(self.main_area)
        details = [
            ("Project Title", "Fake News Detector"),
            ("Project Type", "BCA Mini Project"),
            ("Programming Language", "Python"),
            ("GUI Technology", "Tkinter"),
            ("Database", "SQLite"),
            ("Detection Method", "Python rule-based text pattern analysis")
        ]
        for label, value in details:
            row = tk.Frame(panel, bg=WHITE)
            row.pack(fill="x", padx=22, pady=8)
            tk.Label(row, text=label, bg=WHITE, fg=MUTED,
                     font=("Segoe UI", 10), width=23, anchor="w").pack(side="left")
            tk.Label(row, text=value, bg=WHITE, fg=TEXT,
                     font=("Segoe UI", 10, "bold"), anchor="w").pack(side="left")
        tk.Label(panel, text="This application is an educational prototype. It cannot independently establish whether a real-world news claim is true.",
                 bg=WHITE, fg=MUTED, wraplength=700, justify="left",
                 font=("Segoe UI", 9, "italic")).pack(anchor="w", padx=22, pady=(12, 20))

if __name__ == "__main__":
    root = tk.Tk()
    app = FakeNewsDetectorApp(root)
    root.mainloop()
