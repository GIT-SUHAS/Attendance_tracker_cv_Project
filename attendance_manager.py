import pandas as pd
import os
from datetime import datetime
import cv2
import numpy as np

class AttendanceManager:
    def __init__(self, face_db):
        self.face_db = face_db
        self.attendance_file = None
        self.known_faces = []
        self.known_names = []
        self.load_known_faces()
    
    def load_known_faces(self):
        """Load all known faces from database"""
        faces_data = self.face_db.get_all_faces()
        self.known_names = [name for name, _ in faces_data]
        self.known_faces = [encoding for _, encoding in faces_data]
        print(f"Loaded {len(self.known_names)} known faces")
    
    def create_new_attendance_sheet(self):
        """Create a new Excel attendance sheet"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        os.makedirs("attendance_records", exist_ok=True)
        self.attendance_file = f"attendance_records/attendance_{timestamp}.xlsx"
        
        # Initialize attendance data
        attendance_data = {
            'Name': self.known_names,
            'Status': ['Absent'] * len(self.known_names),
            'Time': [''] * len(self.known_names)
        }
        
        df = pd.DataFrame(attendance_data)
        df.to_excel(self.attendance_file, index=False)
        print(f"Created new attendance sheet: {self.attendance_file}")
        return self.attendance_file
    
    def capture_and_recognize(self):
        """Capture image from webcam and recognize faces"""
        cap = cv2.VideoCapture(0)
        
        if not cap.isOpened():
            print("Error: Could not open camera")
            return
        
        print("Press SPACE to capture attendance or ESC to cancel...")
        
        while True:
            ret, frame = cap.read()
            if not ret:
                print("Error: Could not read frame from camera")
                break
            
            # Get face recognition results for real-time display
            recognized_names, face_locations = self.face_db.recognize_face(frame)
            
            # Draw rectangles and names on the frame
            for i, (top, right, bottom, left) in enumerate(face_locations):
                name = recognized_names[i] if i < len(recognized_names) else "Unknown"
                
                # Draw rectangle around face
                color = (0, 255, 0) if name != "Unknown" else (0, 0, 255)
                cv2.rectangle(frame, (left, top), (right, bottom), color, 2)
                
                # Draw label
                cv2.rectangle(frame, (left, bottom - 35), (right, bottom), color, cv2.FILLED)
                cv2.putText(frame, name, (left + 6, bottom - 6), cv2.FONT_HERSHEY_DUPLEX, 0.6, (255, 255, 255), 1)
            
            # Display the frame
            cv2.imshow('Attendance System - Press SPACE to capture', frame)
            
            key = cv2.waitKey(1) & 0xFF
            if key == 27:  # ESC key
                break
            elif key == 32:  # SPACE key
                # Process the captured frame
                present_people = [name for name in recognized_names if name != "Unknown"]
                self.mark_attendance(present_people)
                print(f"Attendance captured for: {present_people}")
                break
        
        cap.release()
        cv2.destroyAllWindows()
    
    def recognize_faces(self, frame):
        """Recognize faces in the captured frame - legacy method for compatibility"""
        recognized_names, face_locations = self.face_db.recognize_face(frame)
        return [name for name in recognized_names if name != "Unknown"]
    
    def mark_attendance(self, present_people):
        """Update attendance in Excel sheet"""
        if not self.attendance_file:
            print("No attendance sheet created!")
            return
        
        try:
            # Read current attendance
            df = pd.read_excel(self.attendance_file)
            
            # Update attendance for present people
            current_time = datetime.now().strftime("%H:%M:%S")
            
            for person in present_people:
                if person in df['Name'].values:
                    # Find the row index for this person
                    person_index = df[df['Name'] == person].index[0]
                    df.at[person_index, 'Status'] = 'Present'
                    df.at[person_index, 'Time'] = current_time
            
            # Save updated attendance
            df.to_excel(self.attendance_file, index=False)
            print(f"Attendance marked for: {present_people}")
            print(f"Updated attendance saved to: {self.attendance_file}")
            
        except Exception as e:
            print(f"Error updating attendance: {str(e)}")
    
    def capture_for_face_addition(self, name):
        """Capture a face from webcam for adding to database"""
        cap = cv2.VideoCapture(0)
        
        if not cap.isOpened():
            return False, "Could not open camera"
        
        print(f"Position your face in the camera to add {name}")
        print("Press SPACE to capture or ESC to cancel...")
        
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            
            # Show preview with face detection
            _, face_locations = self.face_db.recognize_face(frame)
            
            # Draw rectangles around detected faces
            for (top, right, bottom, left) in face_locations:
                cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)
                cv2.putText(frame, "Face Detected", (left, top - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
            
            cv2.imshow(f'Add Face: {name} - Press SPACE to capture', frame)
            
            key = cv2.waitKey(1) & 0xFF
            if key == 27:  # ESC key
                cap.release()
                cv2.destroyAllWindows()
                return False, "Cancelled by user"
            elif key == 32:  # SPACE key
                if len(face_locations) > 0:
                    # Add face from current frame
                    success, message = self.face_db.add_face_from_frame(frame, name, face_locations[0])
                    cap.release()
                    cv2.destroyAllWindows()
                    if success:
                        self.load_known_faces()  # Reload faces
                    return success, message
                else:
                    print("No face detected. Please position your face in the camera.")
        
        cap.release()
        cv2.destroyAllWindows()
        return False, "Failed to capture face"
