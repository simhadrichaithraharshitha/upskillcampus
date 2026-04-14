# 📂 Smart File Organizer

A simple and efficient Python-based desktop application that automatically organizes files in a selected folder into categorized subfolders. It features a user-friendly GUI built using Tkinter.

---

## 🚀 Features

- 📁 Automatically sorts files into categories:
  - Images
  - Documents
  - Videos
  - Music
  - Python Files
  - Others
- 🖥️ User-friendly graphical interface
- 📜 Real-time logging of file movements
- ⚡ Fast and efficient file handling
- 📌 Supports multiple file formats

---

## 🛠️ Technologies Used

- Python
- Tkinter (GUI)
- OS Module
- Shutil Module

---

## 📦 File Categories

| Category       | Extensions Supported                  |
|---------------|--------------------------------------|
| Images        | .jpg, .png, .jpeg, .gif              |
| Documents     | .pdf, .docx, .txt, .pptx             |
| Videos        | .mp4, .mkv, .avi                     |
| Music         | .mp3, .wav                           |
| Python Files  | .py                                  |
| Others        | Any other file types                 |

---

## ▶️ How to Run

1. Make sure Python is installed on your system.
2. Clone this repository or download the project files.
3. Open terminal/command prompt in the project folder.
4. Run the script:

```bash
python file_organizer.py
```

---

## 🧑‍💻 How It Works

1. Click on **"Choose Folder"** to select a directory.
2. Click on **"Start Organizing"**.
3. The program will:
   - Scan all files in the folder
   - Detect file types
   - Create category folders if not present
   - Move files into respective folders
4. Logs will be displayed in the application window.

---

## 📸 GUI Preview

- Clean dark-themed interface
- Simple navigation buttons
- Scrollable log section

---

## ⚠️ Notes

- Subfolders will be created inside the selected directory.
- Existing files with the same name may be overwritten.
- Avoid selecting system folders.

---

## 💡 Future Improvements

- Add duplicate file handling
- Add undo option
- Support for custom file categories
- Drag-and-drop folder selection

---

## 📄 License

This project is open-source and free to use for educational purposes.

---

## 🙌 Acknowledgements

Developed as part of an internship project to enhance Python and GUI development skills.
