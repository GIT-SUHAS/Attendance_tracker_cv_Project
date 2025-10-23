#!/usr/bin/env python3

from face_database import FaceDatabase
from attendance_manager import AttendanceManager
from gui_simple import AttendanceGUI
import sys

def main():
    print("=== 🚀 AUTOMATED ATTENDANCE SYSTEM ===")
    print("=" * 50)
    
    # Check if GUI mode requested
    if len(sys.argv) > 1 and sys.argv[1].lower() in ['gui', 'g', '--gui']:
        print("🖥️  Starting GUI mode...")
        run_gui()
        return
    
    # Ask user for mode preference
    print("Choose mode:")
    print("1. 🖥️  GUI Mode (Recommended)")
    print("2. ⌨️  Command Line Mode")
    
    while True:
        choice = input("\nEnter your choice (1 or 2): ").strip()
        if choice == '1':
            run_gui()
            break
        elif choice == '2':
            run_command_line()
            break
        else:
            print("Please enter 1 or 2")

def run_gui():
    """Run the GUI version"""
    print("📊 Initializing system...")
    face_db = FaceDatabase()
    attendance_manager = AttendanceManager(face_db)
    
    print(f"✅ System ready! {len(attendance_manager.known_names)} faces loaded")
    if attendance_manager.known_names:
        print(f"👥 Known faces: {', '.join(attendance_manager.known_names)}")
    else:
        print("👥 No faces in database yet. Use the GUI to add some!")
    print("🖥️  Launching GUI...")
    
    # Create and run GUI
    gui = AttendanceGUI(face_db, attendance_manager)
    gui.run()

def run_command_line():
    """Run the command line version"""
    # Initialize components
    print("📊 Initializing system...")
    face_db = FaceDatabase()
    attendance_manager = AttendanceManager(face_db)
    
    print(f"✅ System ready! {len(attendance_manager.known_names)} faces loaded")
    print(f"👥 Known faces: {', '.join(attendance_manager.known_names)}")
    print()
    
    # Create new attendance sheet
    print("📋 Creating new attendance sheet...")
    sheet_path = attendance_manager.create_new_attendance_sheet()
    print(f"✅ Sheet created: {sheet_path}")
    print()
    
    # Start attendance capture
    print("🎥 Starting camera for attendance capture...")
    print("INSTRUCTIONS:")
    print("   👀 Look at the camera")
    print("   ⌨️  Press SPACE to capture attendance")
    print("   🚪 Press ESC to exit")
    print("   🔍 System will recognize faces automatically")
    print()
    
    # Start the capture
    attendance_manager.capture_and_recognize()
    
    print("\n🎯 Attendance session complete!")
    print(f"📊 Check your results in: {sheet_path}")

if __name__ == "__main__":
    main()

#to add individuals to the database
#python -c "from face_database import FaceDatabase; db = FaceDatabase(); db.add_face('name', 'known_faces/name.jpg')"

#to run the GUI version
#python main.py gui

#to manually add individuals to the database
#python -c "from face_database import FaceDatabase; db = FaceDatabase(); db.setup_known_faces()"