"""
Example usage scripts for the Real-Time Object Detector
This file demonstrates various ways to use the detector
"""

from detector import ObjectDetector
import cv2


def example_1_simple_webcam():
    """
    Example 1: Simple webcam detection with default settings
    """
    print("Example 1: Simple Webcam Detection")
    print("-" * 50)
    
    detector = ObjectDetector()
    detector.detect_webcam()


def example_2_high_confidence():
    """
    Example 2: Webcam detection with high confidence threshold
    Only shows very confident detections
    """
    print("Example 2: High Confidence Detection")
    print("-" * 50)
    
    detector = ObjectDetector(conf_threshold=0.8)
    detector.detect_webcam()


def example_3_better_model():
    """
    Example 3: Use more accurate model
    """
    print("Example 3: Using Better Model")
    print("-" * 50)
    
    detector = ObjectDetector(model_path='yolov8m.pt', conf_threshold=0.6)
    detector.detect_webcam()


def example_4_video_processing():
    """
    Example 4: Process video file and save output
    """
    print("Example 4: Video Processing")
    print("-" * 50)
    
    detector = ObjectDetector()
    
    # Replace with your video path
    input_video = "path/to/input_video.mp4"
    output_video = "detected_output.mp4"
    
    detector.detect_video(input_video, output_path=output_video)


def example_5_image_batch_processing():
    """
    Example 5: Process multiple images
    """
    print("Example 5: Batch Image Processing")
    print("-" * 50)
    
    detector = ObjectDetector(conf_threshold=0.5)
    
    # List of images to process
    images = [
        "image1.jpg",
        "image2.jpg",
        "image3.jpg"
    ]
    
    for img_path in images:
        output_path = f"detected_{img_path}"
        print(f"Processing: {img_path}")
        detector.detect_image(img_path, output_path=output_path, display=False)
    
    print("Batch processing complete!")


def example_6_custom_detection():
    """
    Example 6: Custom detection with manual control
    """
    print("Example 6: Custom Detection Loop")
    print("-" * 50)
    
    detector = ObjectDetector()
    cap = cv2.VideoCapture(0)
    
    frame_count = 0
    detection_results = []
    
    print("Running custom detection... Press 'q' to quit")
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        # Run detection every 5 frames for efficiency
        if frame_count % 5 == 0:
            results = detector.model(frame, conf=0.5, verbose=False)
            annotated_frame = results[0].plot()
            
            # Store detection info
            num_objects = len(results[0].boxes)
            detection_results.append(num_objects)
            
            cv2.imshow('Custom Detection', annotated_frame)
        
        frame_count += 1
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cap.release()
    cv2.destroyAllWindows()
    
    # Print statistics
    if detection_results:
        avg_objects = sum(detection_results) / len(detection_results)
        print(f"\nStatistics:")
        print(f"Total frames processed: {len(detection_results)}")
        print(f"Average objects per frame: {avg_objects:.2f}")
        print(f"Max objects in frame: {max(detection_results)}")


def example_7_specific_classes():
    """
    Example 7: Filter for specific object classes
    """
    print("Example 7: Detect Specific Objects (Persons only)")
    print("-" * 50)
    
    detector = ObjectDetector()
    cap = cv2.VideoCapture(0)
    
    print("Detecting only persons... Press 'q' to quit")
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        # Run detection
        results = detector.model(frame, conf=0.5, verbose=False)
        
        # Filter for person class (class 0)
        person_count = 0
        for box in results[0].boxes:
            if int(box.cls[0]) == 0:  # 0 is person class
                person_count += 1
        
        annotated_frame = results[0].plot()
        
        # Add person count
        cv2.putText(annotated_frame, f"Persons: {person_count}", (10, 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        
        cv2.imshow('Person Detection', annotated_frame)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cap.release()
    cv2.destroyAllWindows()


def main():
    """
    Run examples - uncomment the one you want to try
    """
    
    print("Real-Time Object Detector - Examples")
    print("=" * 50)
    print()
    
    # Uncomment the example you want to run:
    
    example_1_simple_webcam()
    # example_2_high_confidence()
    # example_3_better_model()
    # example_4_video_processing()
    # example_5_image_batch_processing()
    # example_6_custom_detection()
    # example_7_specific_classes()


if __name__ == "__main__":
    main()
