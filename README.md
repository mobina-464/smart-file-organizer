# 📂 Smart File Organizer (CLI Tool)

A simple, fast, and smart Command Line Interface (CLI) tool written in Python to automate and organize messy folders based on file extensions.

## ✨ Features
- **Smart Categorization:** Automatically detects and separates Images, Documents, Archives, Audio/Video, and Programs.
- **Beautiful Terminal UI:** Utilizes the `Rich` library to display a clean, colorful execution summary table.
- **File Safety:** Moves files safely using Python's built-in `shutil` without altering any file contents.

## 🚀 Setup and Usage Guide (Without Git)

1. **Download the Project:** Click the green **Code** button at the top of this page, select **Download ZIP**, and extract the files on your computer.
2. **Open Terminal:** Open Command Prompt (CMD) on Windows or Terminal on Mac/Linux inside the project folder.
3. **Install Dependencies:** Run the following command to install the required styling library:
   ```bash
   pip install -r requirements.txt
4. **Run the Program:**  Execute the script and provide the path of the messy folder you want to organize:
   ```bash
   python sorter.py
## 🛠 Tech Stack

* Python 3.x
* Rich (For terminal beautiful output formatting)
* Pathlib & Shutil (Built-in Python libraries for file and directory management)
