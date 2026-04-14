import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox
from tkinter.scrolledtext import ScrolledText

# File categories
FILE_TYPES = {
    "Images": [".jpg", ".png", ".jpeg", ".gif"],
    "Documents": [".pdf", ".docx", ".txt", ".pptx"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Music": [".mp3", ".wav"],
    "Python Files": [".py"],
    "Others": []
}


def detect_category(extension):
    for folder, extensions in FILE_TYPES.items():
        if extension.lower() in extensions:
            return folder
    return "Others"


def organize_files(folder_path, logger):
    moved_count = 0

    for file in os.listdir(folder_path):
        full_path = os.path.join(folder_path, file)

        if os.path.isdir(full_path):
            continue

        ext = os.path.splitext(file)[1]
        folder_name = detect_category(ext)

        destination_folder = os.path.join(folder_path, folder_name)
        os.makedirs(destination_folder, exist_ok=True)

        shutil.move(full_path, os.path.join(destination_folder, file))

        logger(f"Moved: {file} → {folder_name}")
        moved_count += 1

    return moved_count


class OrganizerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart File Organizer")
        self.root.geometry("700x500")
        self.root.config(bg="#1e1e2f")

        tk.Label(root, text="SMART FILE ORGANIZER",
                 font=("Helvetica", 20, "bold"),
                 bg="#1e1e2f",
                 fg="#00ffcc").pack(pady=20)

        self.path_var = tk.StringVar()

        tk.Entry(root, textvariable=self.path_var,
                 width=60, font=("Arial", 12)).pack(pady=10)

        tk.Button(root, text="Choose Folder",
                  command=self.select_folder,
                  bg="#007acc", fg="white",
                  font=("Arial", 11)).pack()

        tk.Button(root, text="Start Organizing",
                  command=self.start_sorting,
                  bg="#00aa55", fg="white",
                  font=("Arial", 12, "bold"),
                  padx=20, pady=10).pack(pady=15)

        self.logs = ScrolledText(root, height=15,
                                 bg="#2d2d44",
                                 fg="white",
                                 font=("Consolas", 10))
        self.logs.pack(fill="both", padx=20, pady=10)

    def select_folder(self):
        folder = filedialog.askdirectory()
        if folder:
            self.path_var.set(folder)

    def write_log(self, msg):
        self.logs.insert(tk.END, msg + "\n")
        self.logs.see(tk.END)

    def start_sorting(self):
        folder = self.path_var.get()

        if not folder:
            messagebox.showwarning("Warning", "Please choose a folder first.")
            return

        self.logs.delete("1.0", tk.END)

        total = organize_files(folder, self.write_log)

        self.write_log(f"\nCompleted! {total} files organized.")
        messagebox.showinfo("Success", "Files Organized Successfully!")


if __name__ == "__main__":
    root = tk.Tk()
    app = OrganizerGUI(root)
    root.mainloop()