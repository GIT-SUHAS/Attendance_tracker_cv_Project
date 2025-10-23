import tkinter as tk
from tkinter import messagebox, filedialog, simpledialog
import threading
import os

class AttendanceGUI:
    def __init__(self, face_db, attendance_manager):
        self.face_db = face_db
        self.attendance_manager = attendance_manager
        
        # Create main window
        self.root = tk.Tk()
        self.root.title("Automated Attendance System")
        self.root.geometry("500x600")
        self.root.configure(bg='#f0f0f0')
        
        self.setup_ui()
    
    def setup_ui(self):
        """Setup the user interface"""
        # Main title
        title_frame = tk.Frame(self.root, bg='#2c3e50', height=80)
        title_frame.pack(fill='x', pady=(0, 20))
        title_frame.pack_propagate(False)
        
        title = tk.Label(title_frame, text="🎯 Automated Attendance System", 
                        font=("Arial", 18, "bold"), fg='white', bg='#2c3e50')
        title.pack(expand=True)
        
        # Main content frame
        content_frame = tk.Frame(self.root, bg='#f0f0f0')
        content_frame.pack(expand=True, fill='both', padx=20, pady=10)
        
        # Face Management Section
        face_section = tk.LabelFrame(content_frame, text="👥 Face Management", 
                                   font=("Arial", 12, "bold"), bg='#f0f0f0', fg='#2c3e50')
        face_section.pack(fill='x', pady=(0, 20))
        
        face_buttons_frame = tk.Frame(face_section, bg='#f0f0f0')
        face_buttons_frame.pack(pady=10)
        
        # Add new face button
        add_face_btn = tk.Button(face_buttons_frame, text="➕ Add New Face", 
                               command=self.add_new_face,
                               font=("Arial", 11), bg='#27ae60', fg='white',
                               width=15, height=2, relief='flat')
        add_face_btn.grid(row=0, column=0, padx=5)
        
        # Manage faces button
        manage_faces_btn = tk.Button(face_buttons_frame, text="⚙️ Manage Faces", 
                                   command=self.manage_faces,
                                   font=("Arial", 11), bg='#3498db', fg='white',
                                   width=15, height=2, relief='flat')
        manage_faces_btn.grid(row=0, column=1, padx=5)
        
        # Setup faces from folder button
        setup_btn = tk.Button(face_buttons_frame, text="📁 Setup from Folder", 
                             command=self.setup_faces,
                             font=("Arial", 11), bg='#9b59b6', fg='white',
                             width=15, height=2, relief='flat')
        setup_btn.grid(row=1, column=0, columnspan=2, pady=5)
        
        # Attendance Section
        attendance_section = tk.LabelFrame(content_frame, text="📊 Attendance Management", 
                                         font=("Arial", 12, "bold"), bg='#f0f0f0', fg='#2c3e50')
        attendance_section.pack(fill='x', pady=(0, 20))
        
        attendance_buttons_frame = tk.Frame(attendance_section, bg='#f0f0f0')
        attendance_buttons_frame.pack(pady=10)
        
        # Create new session button
        new_session_btn = tk.Button(attendance_buttons_frame, text="📋 Start New Session", 
                                  command=self.start_new_session,
                                  font=("Arial", 11), bg='#e67e22', fg='white',
                                  width=15, height=2, relief='flat')
        new_session_btn.grid(row=0, column=0, padx=5)
        
        # Take attendance button
        attendance_btn = tk.Button(attendance_buttons_frame, text="📷 Take Attendance", 
                                 command=self.take_attendance,
                                 font=("Arial", 11), bg='#e74c3c', fg='white',
                                 width=15, height=2, relief='flat')
        attendance_btn.grid(row=0, column=1, padx=5)
        
        # Status section
        status_section = tk.LabelFrame(content_frame, text="📈 Status", 
                                     font=("Arial", 12, "bold"), bg='#f0f0f0', fg='#2c3e50')
        status_section.pack(fill='both', expand=True)
        
        # Known faces info
        self.faces_info_label = tk.Label(status_section, text="", 
                                       font=("Arial", 10), bg='#f0f0f0', 
                                       justify='left', wraplength=450)
        self.faces_info_label.pack(pady=10)
        
        # Status label
        self.status_label = tk.Label(status_section, text="Ready to start", 
                                   font=("Arial", 11, "bold"), bg='#f0f0f0', fg='#27ae60')
        self.status_label.pack(pady=10)
        
        # Update faces info
        self.update_faces_info()
    
    def update_faces_info(self):
        """Update the display of known faces"""
        faces_info = self.face_db.get_all_face_info()
        if faces_info:
            info_text = f"Known faces ({len(faces_info)}):\n"
            names = [face['name'] for face in faces_info]
            info_text += ", ".join(names)
        else:
            info_text = "No faces in database. Add some faces to get started!"
        
        self.faces_info_label.config(text=info_text)
    
    def add_new_face(self):
        """Add a new face using webcam"""
        name = simpledialog.askstring("Add New Face", "Enter the person's name:")
        if not name:
            return
        
        name = name.strip()
        if not name:
            messagebox.showerror("Error", "Please enter a valid name")
            return
        
        self.status_label.config(text=f"Adding face for {name}...", fg='#e67e22')
        self.root.update()
        
        # Run in separate thread to prevent GUI freezing
        threading.Thread(target=self._add_face_thread, args=(name,), daemon=True).start()
    
        def _add_face_thread(self, name):
        """Thread function for adding face"""
        try:
            success, message = self.attendance_manager.capture_for_face_addition(name)
            
            # Update GUI in main thread
            def update_gui():
                if success:
                    self.update_faces_info()
                    self.attendance_manager.load_known_faces()  # Reload faces
                    self.status_label.config(text=f"✅ {message}", fg='#27ae60')
                    messagebox.showinfo("Success", f"Face added successfully for {name}!")
                else:
                    self.status_label.config(text=f"❌ {message}", fg='#e74c3c')
                    messagebox.showerror("Error", message)
            
            self.root.after(100, update_gui)
            
        except Exception as e:
            error_msg = f"Error adding face: {str(e)}"
            def show_error():
                self.status_label.config(text=f"❌ {error_msg}", fg='#e74c3c')
                messagebox.showerror("Error", error_msg)
            
            self.root.after(100, show_error)
    
    def manage_faces(self):
        """Open face management window"""
        self.open_face_manager()
    
    def open_face_manager(self):
        """Open a window to manage existing faces"""
        manager_window = tk.Toplevel(self.root)
        manager_window.title("Face Manager")
        manager_window.geometry("400x500")
        manager_window.configure(bg='#f0f0f0')
        
        # Title
        title = tk.Label(manager_window, text="👥 Face Manager", 
                        font=("Arial", 16, "bold"), bg='#f0f0f0', fg='#2c3e50')
        title.pack(pady=20)
        
        # Faces list frame
        list_frame = tk.Frame(manager_window, bg='#f0f0f0')
        list_frame.pack(expand=True, fill='both', padx=20, pady=10)
        
        # Create listbox with scrollbar
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side='right', fill='y')
        
        faces_listbox = tk.Listbox(list_frame, yscrollcommand=scrollbar.set,
                                  font=("Arial", 11), height=15)
        faces_listbox.pack(side='left', fill='both', expand=True)
        scrollbar.config(command=faces_listbox.yview)
        
        # Populate listbox
        faces_info = self.face_db.get_all_face_info()
        for face in faces_info:
            faces_listbox.insert(tk.END, face['name'])
        
        # Buttons frame
        buttons_frame = tk.Frame(manager_window, bg='#f0f0f0')
        buttons_frame.pack(pady=20)
        
        def delete_selected():
            selection = faces_listbox.curselection()
            if not selection:
                messagebox.showwarning("Warning", "Please select a face to delete")
                return
            
            name = faces_listbox.get(selection[0])
            if messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete {name}?"):
                success, message = self.face_db.delete_face(name)
                if success:
                    faces_listbox.delete(selection[0])
                    self.update_faces_info()
                    self.attendance_manager.load_known_faces()
                    messagebox.showinfo("Success", message)
                else:
                    messagebox.showerror("Error", message)
        
        def refresh_list():
            faces_listbox.delete(0, tk.END)
            faces_info = self.face_db.get_all_face_info()
            for face in faces_info:
                faces_listbox.insert(tk.END, face['name'])
        
        # Delete button
        delete_btn = tk.Button(buttons_frame, text="🗑️ Delete Selected", 
                              command=delete_selected,
                              font=("Arial", 11), bg='#e74c3c', fg='white',
                              width=15, relief='flat')
        delete_btn.pack(side='left', padx=5)
        
        # Refresh button
        refresh_btn = tk.Button(buttons_frame, text="🔄 Refresh", 
                               command=refresh_list,
                               font=("Arial", 11), bg='#3498db', fg='white',
                               width=15, relief='flat')
        refresh_btn.pack(side='left', padx=5)
    
    def setup_faces(self):
        """Setup known faces from folder"""
        try:
            self.status_label.config(text="Setting up faces from folder...", fg='#e67e22')
            self.root.update()
            
            self.face_db.setup_known_faces()
            self.attendance_manager.load_known_faces()
            self.update_faces_info()
            self.status_label.config(text="✅ Faces setup complete!", fg='#27ae60')
            messagebox.showinfo("Success", "Face setup completed. Check console for details.")
        except Exception as e:
            error_msg = f"Error setting up faces: {str(e)}"
            self.status_label.config(text=f"❌ {error_msg}", fg='#e74c3c')
            messagebox.showerror("Error", error_msg)
    
    def start_new_session(self):
        """Start a new attendance session"""
        try:
            if len(self.attendance_manager.known_names) == 0:
                messagebox.showwarning("Warning", "No faces in database! Please add some faces first.")
                return
            
            filename = self.attendance_manager.create_new_attendance_sheet()
            self.status_label.config(text="✅ New session started!", fg='#27ae60')
            messagebox.showinfo("Success", f"New attendance sheet created:\n{os.path.basename(filename)}")
        except Exception as e:
            error_msg = f"Error creating session: {str(e)}"
            self.status_label.config(text=f"❌ {error_msg}", fg='#e74c3c')
            messagebox.showerror("Error", error_msg)
    
    def take_attendance(self):
        """Take attendance using webcam"""
        if not self.attendance_manager.attendance_file:
            messagebox.showwarning("Warning", "Please start a new session first!")
            return
        
        if len(self.attendance_manager.known_names) == 0:
            messagebox.showwarning("Warning", "No faces in database! Please add some faces first.")
            return
        
        try:
            self.status_label.config(text="📷 Taking attendance...", fg='#e67e22')
            # Run in separate thread to prevent GUI freezing
            threading.Thread(target=self._take_attendance_thread, daemon=True).start()
        except Exception as e:
            error_msg = f"Error taking attendance: {str(e)}"
            self.status_label.config(text=f"❌ {error_msg}", fg='#e74c3c')
            messagebox.showerror("Error", error_msg)
    
    def _take_attendance_thread(self):
        """Thread function for taking attendance"""
        try:
            self.attendance_manager.capture_and_recognize()
            self.root.after(100, lambda: self.status_label.config(text="✅ Attendance completed!", fg='#27ae60'))
        except Exception as e:
            error_msg = f"Error: {str(e)}"
            self.root.after(100, lambda: self.status_label.config(text=f"❌ {error_msg}", fg='#e74c3c'))
            self.root.after(100, lambda: messagebox.showerror("Error", error_msg))
    
    def run(self):
        """Start the GUI application"""
        self.root.mainloop()
