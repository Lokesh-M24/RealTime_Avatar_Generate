import cv2
import json
import time
import sys
import os
from detector import FaceAttributeDetector
from send_to_unity import UnitySocketClient, LocalAPIServer

class RealTimeDetector:
    def __init__(self):
        self.detector = FaceAttributeDetector()
        self.unity_client = UnitySocketClient()
        self.file_api = LocalAPIServer()
        
        # Try to connect to Unity via socket
        self.use_socket = self.unity_client.connect_to_unity()
        if not self.use_socket:
            print("Using file-based communication with Unity")
        
        self.last_sent_time = 0
        self.send_interval = 0.5  # Send updates every 500ms
        
    def run(self):
        """Main detection loop"""
        # Initialize camera
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            print("Error: Could not open camera")
            return
        
        print("Starting real-time face detection...")
        print("Press 'q' to quit")
        
        try:
            while True:
                ret, frame = cap.read()
                if not ret:
                    print("Error: Could not read frame")
                    break
                
                # Detect face attributes
                attributes = self.detector.detect_attributes(frame)
                
                # Send to Unity if new detection and enough time passed
                current_time = time.time()
                if (attributes and 
                    current_time - self.last_sent_time > self.send_interval):
                    
                    self.send_to_unity(attributes)
                    self.last_sent_time = current_time
                
                # Draw detection results
                display_frame = self.detector.draw_detection(frame, attributes)
                
                # Show frame
                cv2.imshow('Real-Time Face Detection', display_frame)
                
                # Check for quit
                if cv2.waitKey(1) & 0xFF == ord('q'):
                    break
                    
        except KeyboardInterrupt:
            print("\nInterrupted by user")
        finally:
            # Cleanup
            cap.release()
            cv2.destroyAllWindows()
            if self.use_socket:
                self.unity_client.disconnect()
    
    def send_to_unity(self, attributes):
        """Send attributes to Unity using available method"""
        if self.use_socket:
            self.unity_client.send_attributes(attributes)
        else:
            self.file_api.send_attributes(attributes)

if __name__ == "__main__":
    detector = RealTimeDetector()
    detector.run()