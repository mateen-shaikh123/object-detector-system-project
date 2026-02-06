"""
Real-Time Object Detector using YOLOv8
Supports webcam, video files, and image detection
"""

import cv2
import numpy as np
from ultralytics import YOLO
import argparse
import time


class ObjectDetector:
    def __init__(self, model_path='yolov8n.pt', conf_threshold=0.5):
        """
        Initialize the object detector
        
        Args:
            model_path: Path to YOLO model (yolov8n.pt, yolov8s.pt, etc.)
            conf_threshold: Confidence threshold for detections
        """
        print(f"Loading model: {model_path}")
        self.model = YOLO(model_path)
        self.conf_threshold = conf_threshold
        self.classes = self.model.names
        
    def detect_webcam(self, camera_id=0, show_fps=True):
        """
        Run real-time detection on webcam feed
        
        Args:
            camera_id: Camera device ID (0 for default webcam)
            show_fps: Whether to display FPS counter
        """
        cap = cv2.VideoCapture(camera_id)
        
        if not cap.isOpened():
            print(f"Error: Cannot open camera {camera_id}")
            return
        
        print("Starting webcam detection. Press 'q' to quit, 's' to save screenshot")
        
        fps_counter = []
        frame_count = 0
        
        while True:
            start_time = time.time()
            
            ret, frame = cap.read()
            if not ret:
                print("Failed to grab frame")
                break
            
            # Run detection
            results = self.model(frame, conf=self.conf_threshold, verbose=False)
            
            # Draw results on frame
            annotated_frame = results[0].plot()
            
            # Calculate and display FPS
            fps = 1 / (time.time() - start_time)
            fps_counter.append(fps)
            if len(fps_counter) > 30:
                fps_counter.pop(0)
            
            avg_fps = sum(fps_counter) / len(fps_counter)
            
            if show_fps:
                cv2.putText(annotated_frame, f"FPS: {avg_fps:.1f}", (10, 30),
                           cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            
            # Display detection count
            num_detections = len(results[0].boxes)
            cv2.putText(annotated_frame, f"Objects: {num_detections}", (10, 70),
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            
            cv2.imshow('Real-Time Object Detection', annotated_frame)
            
            # Handle key presses
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                break
            elif key == ord('s'):
                filename = f"detection_screenshot_{frame_count}.jpg"
                cv2.imwrite(filename, annotated_frame)
                print(f"Screenshot saved: {filename}")
            
            frame_count += 1
        
        cap.release()
        cv2.destroyAllWindows()
        print(f"\nAverage FPS: {avg_fps:.2f}")
    
    def detect_video(self, video_path, output_path=None):
        """
        Run detection on video file
        
        Args:
            video_path: Path to input video
            output_path: Path to save output video (optional)
        """
        cap = cv2.VideoCapture(video_path)
        
        if not cap.isOpened():
            print(f"Error: Cannot open video {video_path}")
            return
        
        # Get video properties
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        fps = int(cap.get(cv2.CAP_PROP_FPS))
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        
        # Setup video writer if output path provided
        out = None
        if output_path:
            fourcc = cv2.VideoWriter_fourcc(*'mp4v')
            out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
        
        print(f"Processing video: {video_path}")
        print(f"Resolution: {width}x{height}, FPS: {fps}, Frames: {total_frames}")
        
        frame_count = 0
        
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            
            # Run detection
            results = self.model(frame, conf=self.conf_threshold, verbose=False)
            annotated_frame = results[0].plot()
            
            # Write to output if specified
            if out:
                out.write(annotated_frame)
            
            # Display progress
            frame_count += 1
            if frame_count % 30 == 0:
                progress = (frame_count / total_frames) * 100
                print(f"Progress: {progress:.1f}% ({frame_count}/{total_frames})")
            
            # Show frame
            cv2.imshow('Video Detection', annotated_frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        
        cap.release()
        if out:
            out.release()
        cv2.destroyAllWindows()
        
        if output_path:
            print(f"Output saved to: {output_path}")
    
    def detect_image(self, image_path, output_path=None, display=True):
        """
        Run detection on single image
        
        Args:
            image_path: Path to input image
            output_path: Path to save output image (optional)
            display: Whether to display the result
        """
        # Load image
        image = cv2.imread(image_path)
        if image is None:
            print(f"Error: Cannot load image {image_path}")
            return
        
        # Run detection
        results = self.model(image, conf=self.conf_threshold, verbose=False)
        annotated_image = results[0].plot()
        
        # Print detection results
        print(f"\nDetections in {image_path}:")
        for box in results[0].boxes:
            cls_id = int(box.cls[0])
            conf = float(box.conf[0])
            class_name = self.classes[cls_id]
            print(f"  - {class_name}: {conf:.2f}")
        
        # Save if output path provided
        if output_path:
            cv2.imwrite(output_path, annotated_image)
            print(f"Output saved to: {output_path}")
        
        # Display if requested
        if display:
            cv2.imshow('Image Detection', annotated_image)
            print("Press any key to close...")
            cv2.waitKey(0)
            cv2.destroyAllWindows()
        
        return annotated_image


def main():
    parser = argparse.ArgumentParser(description='Real-Time Object Detector')
    parser.add_argument('--mode', type=str, default='webcam',
                       choices=['webcam', 'video', 'image'],
                       help='Detection mode')
    parser.add_argument('--source', type=str, default='0',
                       help='Source: camera ID for webcam, file path for video/image')
    parser.add_argument('--output', type=str, default=None,
                       help='Output path for saving results')
    parser.add_argument('--model', type=str, default='yolov8n.pt',
                       help='YOLO model path (yolov8n.pt, yolov8s.pt, yolov8m.pt, etc.)')
    parser.add_argument('--conf', type=float, default=0.5,
                       help='Confidence threshold (0-1)')
    
    args = parser.parse_args()
    
    # Initialize detector
    detector = ObjectDetector(model_path=args.model, conf_threshold=args.conf)
    
    # Run appropriate detection mode
    if args.mode == 'webcam':
        camera_id = int(args.source) if args.source.isdigit() else 0
        detector.detect_webcam(camera_id=camera_id)
    elif args.mode == 'video':
        detector.detect_video(args.source, output_path=args.output)
    elif args.mode == 'image':
        detector.detect_image(args.source, output_path=args.output)


if __name__ == "__main__":
    main()
