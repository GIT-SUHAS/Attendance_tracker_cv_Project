import sqlite3
import cv2
import numpy as np
import os
import pickle
import face_recognition
from PIL import Image

class FaceDatabase:
    def __init__(self, db_path="database/faces.db"):
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """Initialize SQLite database"""
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS faces (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE NOT NULL,
                encoding BLOB NOT NULL,
                image_path TEXT
            )
        ''')
        conn.commit()
        
        # Check if the database is empty and populate if necessary
        cursor.execute('SELECT COUNT(*) FROM faces')
        if cursor.fetchone()[0] == 0:
            self.setup_known_faces()
            
        conn.close()

    def add_face(self, name, image_path):
        """Add a face encoding to database using face_recognition library"""
        try:
            # Load the image
            image = face_recognition.load_image_file(image_path)
            
            # Find face encodings
            face_encodings = face_recognition.face_encodings(image)
            
            if len(face_encodings) == 0:
                return False, "No face found in image"
            
            # Use the first face encoding found
            face_encoding = face_encodings[0]
            
            # Store in database
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            try:
                # Convert numpy array to bytes for storage
                encoding_bytes = pickle.dumps(face_encoding)
                cursor.execute('''
                    INSERT INTO faces (name, encoding, image_path)
                    VALUES (?, ?, ?)
                ''', (name, encoding_bytes, image_path))
                conn.commit()
                return True, "Face added successfully"
            except sqlite3.IntegrityError:
                return False, "Person already exists in database"
            finally:
                conn.close()
                
        except Exception as e:
            return False, f"Error processing image: {str(e)}"
    
    def get_all_faces(self):
        """Retrieve all face encodings and names"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('SELECT name, encoding FROM faces')
        
        faces = []
        for row in cursor.fetchall():
            name = row[0]
            # Convert bytes back to numpy array
            encoding = pickle.loads(row[1])
            faces.append((name, encoding))
        
        conn.close()
        return faces
    
    def get_all_face_info(self):
        """Retrieve all face information including paths"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('SELECT name, image_path FROM faces')
        
        faces_info = []
        for row in cursor.fetchall():
            faces_info.append({'name': row[0], 'image_path': row[1]})
        
        conn.close()
        return faces_info
    
    def delete_face(self, name):
        """Delete a face from the database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            cursor.execute('DELETE FROM faces WHERE name = ?', (name,))
            if cursor.rowcount > 0:
                conn.commit()
                return True, "Face deleted successfully"
            else:
                return False, "Face not found in database"
        except Exception as e:
            return False, f"Error deleting face: {str(e)}"
        finally:
            conn.close()
    
    def setup_known_faces(self, faces_folder="known_faces"):
        """Setup database with images from known_faces folder"""
        if not os.path.exists(faces_folder):
            os.makedirs(faces_folder)
            print(f"Created {faces_folder} folder. Please add photos with names as filenames.")
            return
        
        for filename in os.listdir(faces_folder):
            if filename.lower().endswith(('.jpg', '.jpeg', '.png')):
                name = os.path.splitext(filename)[0]
                image_path = os.path.join(faces_folder, filename)
                success, message = self.add_face(name, image_path)
                print(f"{name}: {message}")
    
    def recognize_face(self, frame, face_locations=None):
        """Recognize faces in a frame using face_recognition library"""
        try:
            # Convert BGR to RGB (OpenCV uses BGR, face_recognition uses RGB)
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            
            # Find face locations if not provided
            if face_locations is None:
                face_locations = face_recognition.face_locations(rgb_frame)
            
            # Get face encodings for all faces in the frame
            face_encodings = face_recognition.face_encodings(rgb_frame, face_locations)
            
            # Get known faces from database
            known_faces = self.get_all_faces()
            if not known_faces:
                return [], face_locations
            
            known_names = [name for name, _ in known_faces]
            known_encodings = [encoding for _, encoding in known_faces]
            
            recognized_names = []
            
            for face_encoding in face_encodings:
                # Compare with known faces
                matches = face_recognition.compare_faces(known_encodings, face_encoding, tolerance=0.6)
                name = "Unknown"
                
                # Use the known face with the smallest distance to the new face
                face_distances = face_recognition.face_distance(known_encodings, face_encoding)
                best_match_index = np.argmin(face_distances)
                
                if matches[best_match_index]:
                    name = known_names[best_match_index]
                
                recognized_names.append(name)
            
            return recognized_names, face_locations
            
        except Exception as e:
            print(f"Error in face recognition: {str(e)}")
            return [], []

    def add_face_from_frame(self, frame, name, face_location=None):
        """Add a face directly from a camera frame"""
        try:
            # Convert BGR to RGB
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            
            # If no face location provided, find faces
            if face_location is None:
                face_locations = face_recognition.face_locations(rgb_frame)
                if len(face_locations) == 0:
                    return False, "No face found in frame"
                face_location = face_locations[0]  # Use first face found
            
            # Get face encoding
            face_encodings = face_recognition.face_encodings(rgb_frame, [face_location])
            if len(face_encodings) == 0:
                return False, "Could not encode face"
            
            face_encoding = face_encodings[0]
            
            # Save the face image
            os.makedirs("known_faces", exist_ok=True)
            image_path = f"known_faces/{name}.jpg"
            
            # Extract face region and save
            top, right, bottom, left = face_location
            face_image = frame[top:bottom, left:right]
            cv2.imwrite(image_path, face_image)
            
            # Store in database
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            try:
                encoding_bytes = pickle.dumps(face_encoding)
                cursor.execute('''
                    INSERT INTO faces (name, encoding, image_path)
                    VALUES (?, ?, ?)
                ''', (name, encoding_bytes, image_path))
                conn.commit()
                return True, "Face added successfully from camera"
            except sqlite3.IntegrityError:
                return False, "Person already exists in database"
            finally:
                conn.close()
                
        except Exception as e:
            return False, f"Error adding face from frame: {str(e)}"
