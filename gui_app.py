"""
GUI Application for Real-Time Object Detection
Easy-to-use interface for running object detection
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import cv2
from PIL import Image, ImageTk
from ultralytics import YOLO
import threading
import time


class ObjectDetectorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Real-Time Object Detector")
        self.root.geometry("1200x700")
        
        # Variables
        self.model = None
        self.is_running = False
        self.cap = None
        self.current_mode = "webcam"
        
        # Setup UI
        self.setup_ui()
        
        # Load default model
        self.load_model()
    
    def setup_ui(self):
        # Control Panel (Left)
        control_frame = ttk.Frame(self.root, padding="10")
        control_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Model Selection
        ttk.Label(control_frame, text="Model:", font=('Arial', 10, 'bold')).grid(row=0, column=0, sticky=tk.W, pady=5)
        self.model_var = tk.StringVar(value="yolov8n.pt")
        model_combo = ttk.Combobox(control_frame, textvariable=self.model_var, 
                                   values=["yolov8n.pt", "yolov8s.pt", "yolov8m.pt", "yolov8l.pt", "yolov8x.pt"],
                                   state="readonly", width=15)
        model_combo.grid(row=0, column=1, pady=5)
        model_combo.bind('<<ComboboxSelected>>', lambda e: self.load_model())
        
        # Confidence Threshold
        ttk.Label(control_frame, text="Confidence:", font=('Arial', 10, 'bold')).grid(row=1, column=0, sticky=tk.W, pady=5)
        self.conf_var = tk.DoubleVar(value=0.5)
        conf_scale = ttk.Scale(control_frame, from_=0.1, to=1.0, variable=self.conf_var, orient=tk.HORIZONTAL, length=150)
        conf_scale.grid(row=1, column=1, pady=5)
        self.conf_label = ttk.Label(control_frame, text="0.50")
        self.conf_label.grid(row=1, column=2, pady=5)
        conf_scale.config(command=self.update_conf_label)
        
        # Source Selection
        ttk.Label(control_frame, text="Source:", font=('Arial', 10, 'bold')).grid(row=2, column=0, sticky=tk.W, pady=5)
        self.source_var = tk.StringVar(value="Webcam")
        source_combo = ttk.Combobox(control_frame, textvariable=self.source_var,
                                   values=["Webcam", "Video File", "Image File"],
                                   state="readonly", width=15)
        source_combo.grid(row=2, column=1, pady=5)
        source_combo.bind('<<ComboboxSelected>>', self.on_source_change)
        
        # File Selection Button
        self.file_btn = ttk.Button(control_frame, text="Select File", command=self.select_file, state=tk.DISABLED)
        self.file_btn.grid(row=3, column=0, columnspan=2, pady=10)
        
        self.file_path_label = ttk.Label(control_frame, text="", wraplength=200)
        self.file_path_label.grid(row=4, column=0, columnspan=3, pady=5)
        
        # Control Buttons
        ttk.Separator(control_frame, orient=tk.HORIZONTAL).grid(row=5, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=10)
        
        self.start_btn = ttk.Button(control_frame, text="Start Detection", command=self.start_detection, width=20)
        self.start_btn.grid(row=6, column=0, columnspan=2, pady=5)
        
        self.stop_btn = ttk.Button(control_frame, text="Stop Detection", command=self.stop_detection, state=tk.DISABLED, width=20)
        self.stop_btn.grid(row=7, column=0, columnspan=2, pady=5)
        
        self.screenshot_btn = ttk.Button(control_frame, text="Save Screenshot", command=self.save_screenshot, state=tk.DISABLED, width=20)
        self.screenshot_btn.grid(row=8, column=0, columnspan=2, pady=5)
        
        # Statistics
        ttk.Separator(control_frame, orient=tk.HORIZONTAL).grid(row=9, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=10)
        
        ttk.Label(control_frame, text="Statistics:", font=('Arial', 10, 'bold')).grid(row=10, column=0, columnspan=2, sticky=tk.W, pady=5)
        
        self.fps_label = ttk.Label(control_frame, text="FPS: 0.0", font=('Arial', 9))
        self.fps_label.grid(row=11, column=0, columnspan=2, sticky=tk.W, pady=2)
        
        self.objects_label = ttk.Label(control_frame, text="Objects: 0", font=('Arial', 9))
        self.objects_label.grid(row=12, column=0, columnspan=2, sticky=tk.W, pady=2)
        
        self.status_label = ttk.Label(control_frame, text="Status: Ready", font=('Arial', 9))
        self.status_label.grid(row=13, column=0, columnspan=2, sticky=tk.W, pady=2)
        
        # Video Display (Right)
        display_frame = ttk.Frame(self.root, padding="10")
        display_frame.grid(row=0, column=1, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        self.canvas = tk.Canvas(display_frame, width=800, height=600, bg='black')
        self.canvas.pack()
        
        # Configure grid weights
        self.root.columnconfigure(1, weight=1)
        self.root.rowconfigure(0, weight=1)
    
    def update_conf_label(self, value):
        self.conf_label.config(text=f"{float(value):.2f}")
    
    def load_model(self):
        try:
            model_name = self.model_var.get()
            self.status_label.config(text=f"Loading {model_name}...")
            self.root.update()
            
            self.model = YOLO(model_name)
            self.status_label.config(text=f"Model loaded: {model_name}")
            messagebox.showinfo("Success", f"Model {model_name} loaded successfully!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load model: {str(e)}")
            self.status_label.config(text="Error loading model")
    
    def on_source_change(self, event=None):
        source = self.source_var.get()
        if source == "Webcam":
            self.file_btn.config(state=tk.DISABLED)
            self.file_path_label.config(text="")
            self.current_mode = "webcam"
        else:
            self.file_btn.config(state=tk.NORMAL)
            self.current_mode = "file"
    
    def select_file(self):
        source = self.source_var.get()
        if source == "Video File":
            filename = filedialog.askopenfilename(
                title="Select Video File",
                filetypes=[("Video files", "*.mp4 *.avi *.mov *.mkv"), ("All files", "*.*")]
            )
        else:  # Image File
            filename = filedialog.askopenfilename(
                title="Select Image File",
                filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp"), ("All files", "*.*")]
            )
        
        if filename:
            self.file_path_label.config(text=f"Selected: {filename.split('/')[-1]}")
            self.selected_file = filename
    
    def start_detection(self):
        if self.model is None:
            messagebox.showerror("Error", "Please load a model first!")
            return
        
        self.is_running = True
        self.start_btn.config(state=tk.DISABLED)
        self.stop_btn.config(state=tk.NORMAL)
        self.screenshot_btn.config(state=tk.NORMAL)
        
        # Start detection in separate thread
        thread = threading.Thread(target=self.run_detection, daemon=True)
        thread.start()
    
    def stop_detection(self):
        self.is_running = False
        if self.cap:
            self.cap.release()
        self.start_btn.config(state=tk.NORMAL)
        self.stop_btn.config(state=tk.DISABLED)
        self.screenshot_btn.config(state=tk.DISABLED)
        self.status_label.config(text="Status: Stopped")
    
    def run_detection(self):
        source = self.source_var.get()
        
        try:
            if source == "Webcam":
                self.cap = cv2.VideoCapture(0)
            elif source == "Video File":
                if not hasattr(self, 'selected_file'):
                    messagebox.showerror("Error", "Please select a video file!")
                    self.stop_detection()
                    return
                self.cap = cv2.VideoCapture(self.selected_file)
            else:  # Image File
                if not hasattr(self, 'selected_file'):
                    messagebox.showerror("Error", "Please select an image file!")
                    self.stop_detection()
                    return
                self.process_image()
                return
            
            if not self.cap.isOpened():
                messagebox.showerror("Error", "Cannot open video source!")
                self.stop_detection()
                return
            
            self.status_label.config(text="Status: Running")
            fps_counter = []
            
            while self.is_running:
                start_time = time.time()
                
                ret, frame = self.cap.read()
                if not ret:
                    break
                
                # Run detection
                results = self.model(frame, conf=self.conf_var.get(), verbose=False)
                annotated_frame = results[0].plot()
                
                # Calculate FPS
                fps = 1 / (time.time() - start_time)
                fps_counter.append(fps)
                if len(fps_counter) > 30:
                    fps_counter.pop(0)
                avg_fps = sum(fps_counter) / len(fps_counter)
                
                # Update statistics
                num_objects = len(results[0].boxes)
                self.fps_label.config(text=f"FPS: {avg_fps:.1f}")
                self.objects_label.config(text=f"Objects: {num_objects}")
                
                # Store current frame for screenshot
                self.current_frame = annotated_frame.copy()
                
                # Display frame
                self.display_frame(annotated_frame)
            
            self.cap.release()
            
        except Exception as e:
            messagebox.showerror("Error", f"Detection error: {str(e)}")
            self.stop_detection()
    
    def process_image(self):
        try:
            # Load and process image
            image = cv2.imread(self.selected_file)
            results = self.model(image, conf=self.conf_var.get(), verbose=False)
            annotated_image = results[0].plot()
            
            # Update statistics
            num_objects = len(results[0].boxes)
            self.objects_label.config(text=f"Objects: {num_objects}")
            self.status_label.config(text="Status: Image processed")
            
            # Store for screenshot
            self.current_frame = annotated_image.copy()
            
            # Display
            self.display_frame(annotated_image)
            
        except Exception as e:
            messagebox.showerror("Error", f"Image processing error: {str(e)}")
        finally:
            self.stop_detection()
    
    def display_frame(self, frame):
        # Convert BGR to RGB
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        # Resize to fit canvas
        height, width = frame_rgb.shape[:2]
        canvas_width = 800
        canvas_height = 600
        
        # Calculate scaling
        scale = min(canvas_width / width, canvas_height / height)
        new_width = int(width * scale)
        new_height = int(height * scale)
        
        frame_resized = cv2.resize(frame_rgb, (new_width, new_height))
        
        # Convert to PhotoImage
        image = Image.fromarray(frame_resized)
        photo = ImageTk.PhotoImage(image=image)
        
        # Update canvas
        self.canvas.delete("all")
        self.canvas.create_image(canvas_width // 2, canvas_height // 2, image=photo, anchor=tk.CENTER)
        self.canvas.image = photo  # Keep reference
    
    def save_screenshot(self):
        if hasattr(self, 'current_frame'):
            filename = filedialog.asksaveasfilename(
                defaultextension=".jpg",
                filetypes=[("JPEG", "*.jpg"), ("PNG", "*.png"), ("All files", "*.*")]
            )
            if filename:
                cv2.imwrite(filename, self.current_frame)
                messagebox.showinfo("Success", f"Screenshot saved to {filename}")


def main():
    root = tk.Tk()
    app = ObjectDetectorGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
