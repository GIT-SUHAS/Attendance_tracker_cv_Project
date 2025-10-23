# 🎯 Automated Attendance System

A computer vision-based automated attendance tracking system using facial recognition. This system allows you to mark attendance by simply looking at the camera, eliminating the need for manual roll calls.

## ✨ Features

- **Face Recognition**: Automatically recognizes and marks attendance for registered faces
- **GUI Interface**: User-friendly graphical interface for easy operation
- **Live Camera Feed**: Real-time face detection and recognition with visual feedback
- **Database Management**: SQLite database for storing face encodings and data
- **Excel Export**: Attendance records saved as Excel files with timestamps
- **Face Management**: Add, view, and delete registered faces through the GUI
- **Bulk Setup**: Import multiple faces from a folder at once
- **Command Line & GUI Modes**: Flexible operation modes for different use cases

## 🛠️ Technologies Used

- **Python 3.x**
- **OpenCV**: Camera access and image processing
- **face_recognition**: Face detection and encoding
- **dlib**: Face landmark detection (required by face_recognition)
- **Tkinter**: GUI framework
- **SQLite**: Database for face storage
- **Pandas**: Excel file generation and manipulation
- **NumPy**: Numerical operations

## 📋 Prerequisites

- Python 3.7 or higher
- Webcam/Camera
- macOS, Windows, or Linux

## 🚀 Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/GIT-SUHAS/Attendance_tracker_cv_Project.git
   cd Attendance_tracker_cv_Project
   ```

2. **Install required packages**
   ```bash
   pip install -r requirements.txt
   ```

   **Note**: Installing `dlib` might require additional steps on some systems:
   - **macOS**: `brew install cmake`
   - **Linux**: `sudo apt-get install cmake`
   - **Windows**: May require Visual Studio Build Tools

## 📁 Project Structure

```
attendance_system/
├── main.py                    # Main entry point
├── face_database.py           # Face database management
├── attendance_manager.py      # Attendance tracking logic
├── gui.py                     # Full-featured GUI (alternative)
├── gui_simple.py             # Simplified GUI implementation
├── requirements.txt          # Python dependencies
├── database/
│   └── faces.db              # SQLite database
├── known_faces/              # Folder for face images
│   ├── person1.jpg
│   ├── person2.jpg
│   └── ...
└── attendance_records/       # Generated attendance Excel files
    └── attendance_YYYYMMDD_HHMMSS.xlsx
```

## 🎮 Usage

### Running the Application

**GUI Mode (Recommended)**:
```bash
python main.py
# Then select option 1 for GUI mode
```

Or directly:
```bash
python main.py gui
```

**Command Line Mode**:
```bash
python main.py
# Then select option 2 for command line mode
```

### Adding Faces

**Method 1: Through GUI**
1. Click "➕ Add New Face"
2. Enter the person's name
3. Position face in camera
4. Press SPACE to capture

**Method 2: Bulk Import from Folder**
1. Place images in `known_faces/` folder
2. Name files as `personname.jpg` (e.g., `john.jpg`, `jane.png`)
3. Click "📁 Setup from Folder" in GUI

**Method 3: Command Line**
```bash
python -c "from face_database import FaceDatabase; db = FaceDatabase(); db.add_face('Name', 'known_faces/name.jpg')"
```

### Taking Attendance

1. Click "📋 Start New Session" to create a new attendance sheet
2. Click "📷 Take Attendance"
3. Look at the camera
4. Press SPACE to capture and mark attendance
5. Check the generated Excel file in `attendance_records/`

### Managing Faces

- Click "⚙️ Manage Faces" to view all registered faces
- Select and delete faces as needed
- Refresh the list to see updates

## 📊 Attendance Records

Attendance is saved as Excel files with the following format:

| Name    | Status  | Time     |
|---------|---------|----------|
| John    | Present | 10:30:15 |
| Jane    | Absent  |          |
| Bob     | Present | 10:30:15 |

Files are named with timestamps: `attendance_YYYYMMDD_HHMMSS.xlsx`

## 🔑 Key Controls

**During Face Capture/Attendance:**
- **SPACE**: Capture current frame
- **ESC**: Cancel/Exit

## 🎨 GUI Features

- **Face Management Section**
  - Add new faces via webcam
  - Manage existing faces (view/delete)
  - Bulk setup from folder

- **Attendance Management Section**
  - Start new attendance session
  - Take attendance with live preview
  - Visual feedback with colored rectangles (Green = Recognized, Red = Unknown)

- **Status Display**
  - Shows all registered faces
  - Real-time status updates
  - Color-coded messages

## 🔧 Configuration

The system uses the following defaults (can be modified in code):

- **Database Path**: `database/faces.db`
- **Known Faces Folder**: `known_faces/`
- **Attendance Records Folder**: `attendance_records/`
- **Recognition Tolerance**: 0.6 (lower = stricter matching)

## 🐛 Troubleshooting

**Camera not opening:**
- Check if camera is being used by another application
- Verify camera permissions

**Face not recognized:**
- Ensure good lighting
- Face should be clearly visible and front-facing
- Try re-adding the face with better quality image

**Installation errors with dlib:**
- Install cmake first
- On Windows, install Visual Studio Build Tools
- Consider using pre-built wheels

**No faces detected:**
- Ensure proper lighting
- Move closer to camera
- Remove obstructions (glasses, hat, mask)

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest features
- Submit pull requests

## 📝 License

This project is open source and available for educational and personal use.

## 👥 Authors

- Suhas Bajjuri ([@GIT-SUHAS](https://github.com/GIT-SUHAS))

## 🙏 Acknowledgments

- Built using the excellent [face_recognition](https://github.com/ageitgey/face_recognition) library by Adam Geitgey
- Uses [dlib](http://dlib.net/) for face detection
- OpenCV for camera and image processing

## 📧 Contact

For questions or support, please open an issue on GitHub.

---

**Happy Tracking! 🎓**

