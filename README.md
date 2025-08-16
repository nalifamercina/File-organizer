# 📂 Automated File Organizer  

A Python-based CLI tool that **automatically organizes files** in a given directory by their extensions.  
Files are sorted into categories like `Documents`, `Images`, `Python_Code`, and `Other`.  
The tool also handles **conflicts, errors, and logging** to provide a clean and reliable experience.  

## 🚀 Features  
✅ Recursively scans directories and subdirectories  
✅ Detects file types and moves them to categorized folders  
✅ Creates missing folders automatically  
✅ Handles duplicate filenames safely (`report(1).txt`)  
✅ Logs all operations with timestamps (`organizer.log`)  
✅ Dry-run mode to preview changes before applying  
✅ CLI-based with `argparse` support  

## 🛠️ Tech Stack  
- **Language:** Python 3.8+  
- **Libraries:** `pathlib`, `shutil`, `logging`, `argparse`  

## 📂 File Categories  
- `.py` → **Python_Code**  
- `.txt` → **Documents**  
- `.jpg` → **Images**  
- Everything else → **Other**  

## ⚡ How to Run  

1. Clone this repository:
   git clone https://github.com/nalifamercina/File-organizer.git
   cd File-organizer

2. Run in dry-run mode (preview changes):
python organizer.py test_files --dry-run

3. Run actual file organization:
python organizer.py test_files

📊 Example Output

✅ Moved photo.jpg → Images
✅ Moved song.mp3 → Audio
✅ Moved script.py → Python_Code
✅ Moved report.txt → Documents

📊 Summary Report
Files moved: 4
Errors: 0

📝 Learning Outcomes

. Mastered Python’s file system APIs (os, pathlib, shutil)

. Learned defensive programming with error handling

. Built a CLI tool with argparse

. Implemented logging & reporting for transparency

. Gained skills in real-world automation scripting

🌟 Future Enhancements

. Add GUI for drag & drop functionality

. Support for custom categories via JSON config

. Integration with cloud storage (Google Drive, OneDrive)

👩‍💻 Author

Nalifa Mercina ✨
Python Developer | Automation Enthusiast | Lifelong Learner 🚀
