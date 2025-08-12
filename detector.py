import cv2
import mediapipe as mp
import numpy as np
import json
from typing import Dict, Optional, Tuple
import time

class FaceAttributeDetector:
    def __init__(self):
        # Initialize MediaPipe components
        self.mp_face_detection = mp.solutions.face_detection
        self.mp_face_mesh = mp.solutions.face_mesh
        self.mp_drawing = mp.solutions.drawing_utils
        
        # Initialize face detection and mesh
        self.face_detection = self.mp_face_detection.FaceDetection(
            model_selection=0, min_detection_confidence=0.7
        )
        self.face_mesh = self.mp_face_mesh.FaceMesh(
            static_image_mode=False,
            max_num_faces=1,
            refine_landmarks=True,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.5
        )
        
        # Track current person
        self.current_person_id = None
        self.person_lock_time = 0
        self.lock_duration = 2.0  # seconds
        
    def detect_skin_tone(self, face_region: np.ndarray) -> str:
        """Analyze skin tone from face region"""
        # Convert to LAB color space for better skin tone analysis
        lab = cv2.cvtColor(face_region, cv2.COLOR_BGR2LAB)
        
        # Get mean values
        l_mean = np.mean(lab[:, :, 0])  # Lightness
        a_mean = np.mean(lab[:, :, 1])  # Green-Red
        b_mean = np.mean(lab[:, :, 2])  # Blue-Yellow
        
        # Simple skin tone classification based on lightness
        if l_mean > 180:
            return "very_light"
        elif l_mean > 160:
            return "light"
        elif l_mean > 140:
            return "medium"
        elif l_mean > 120:
            return "dark"
        else:
            return "very_dark"
    
    def detect_hair_color(self, image: np.ndarray, face_landmarks) -> str:
        """Detect hair color from top region of face"""
        h, w = image.shape[:2]
        
        # Get forehead region landmarks for hair detection
        forehead_points = []
        if face_landmarks:
            for landmark in face_landmarks.landmark[:50]:  # Use top landmarks
                x = int(landmark.x * w)
                y = int(landmark.y * h)
                forehead_points.append((x, y))
        
        if not forehead_points:
            return "unknown"
        
        # Extend upward from forehead to capture hair
        min_y = min([p[1] for p in forehead_points])
        hair_y_start = max(0, min_y - 80)
        hair_region = image[hair_y_start:min_y, :]
        
        if hair_region.size == 0:
            return "unknown"
        
        # Convert to HSV for better color analysis
        hsv = cv2.cvtColor(hair_region, cv2.COLOR_BGR2HSV)
        
        # Analyze dominant colors
        mean_hue = np.mean(hsv[:, :, 0])
        mean_sat = np.mean(hsv[:, :, 1])
        mean_val = np.mean(hsv[:, :, 2])
        
        # Hair color classification
        if mean_val < 50:
            return "black"
        elif mean_val < 100 and mean_sat > 50:
            return "brown"
        elif mean_hue > 15 and mean_hue < 25 and mean_sat > 30:
            return "blonde"
        elif mean_hue > 0 and mean_hue < 15 and mean_sat > 50:
            return "red"
        elif mean_val > 150:
            return "gray"
        else:
            return "brown"  # Default
    
    def estimate_age_gender(self, face_region: np.ndarray) -> Tuple[int, str]:
        """Simple age and gender estimation based on face features"""
        # Convert to grayscale for analysis
        gray = cv2.cvtColor(face_region, cv2.COLOR_BGR2GRAY)
        
        # Simple heuristics - in real implementation, use trained models
        # For demo purposes, using basic image analysis
        
        # Age estimation based on face texture and features
        # Calculate edge density (wrinkles indicator)
        edges = cv2.Canny(gray, 50, 150)
        edge_density = np.sum(edges > 0) / edges.size
        
        # Rough age estimation
        if edge_density > 0.05:
            age = np.random.randint(40, 65)
        elif edge_density > 0.03:
            age = np.random.randint(25, 40)
        else:
            age = np.random.randint(18, 25)
        
        # Gender estimation based on face shape (simplified)
        h, w = face_region.shape[:2]
        aspect_ratio = w / h
        
        # Simple gender classification
        if aspect_ratio > 0.85:
            gender = "male"
        else:
            gender = "female"
            
        return age, gender
    
    def is_same_person(self, current_detection) -> bool:
        """Check if current detection is same person as locked"""
        if self.current_person_id is None:
            return False
        
        # Simple person consistency check
        current_time = time.time()
        if current_time - self.person_lock_time > 5.0:  # Reset after 5 seconds
            self.current_person_id = None
            return False
        
        return True
    
    def detect_attributes(self, image: np.ndarray) -> Optional[Dict]:
        """Main detection function"""
        rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        
        # Detect faces
        detection_results = self.face_detection.process(rgb_image)
        
        if not detection_results.detections:
            # No face detected, reset person lock
            self.current_person_id = None
            return None
        
        # Use only the first detection (single person requirement)
        detection = detection_results.detections[0]
        
        # Check if this is the same person (if locked)
        if self.is_same_person(detection):
            return None  # Return None to maintain current character
        
        # Get face landmarks
        mesh_results = self.face_mesh.process(rgb_image)
        
        if not mesh_results.multi_face_landmarks:
            return None
        
        face_landmarks = mesh_results.multi_face_landmarks[0]
        
        # Extract face region
        h, w = image.shape[:2]
        bbox = detection.location_data.relative_bounding_box
        
        x = int(bbox.xmin * w)
        y = int(bbox.ymin * h)
        face_w = int(bbox.width * w)
        face_h = int(bbox.height * h)
        
        # Ensure bounds
        x = max(0, x)
        y = max(0, y)
        face_w = min(face_w, w - x)
        face_h = min(face_h, h - y)
        
        face_region = image[y:y+face_h, x:x+face_w]
        
        if face_region.size == 0:
            return None
        
        # Detect attributes
        skin_tone = self.detect_skin_tone(face_region)
        hair_color = self.detect_hair_color(image, face_landmarks)
        age, gender = self.estimate_age_gender(face_region)
        
        # Lock this person
        self.current_person_id = detection
        self.person_lock_time = time.time()
        
        attributes = {
            "age": age,
            "gender": gender,
            "skin_tone": skin_tone,
            "hair_color": hair_color,
            "timestamp": time.time()
        }
        
        return attributes
    
    def draw_detection(self, image: np.ndarray, attributes: Dict) -> np.ndarray:
        """Draw detection results on image"""
        if attributes:
            text = f"Age: {attributes['age']}, Gender: {attributes['gender']}"
            text2 = f"Skin: {attributes['skin_tone']}, Hair: {attributes['hair_color']}"
            
            cv2.putText(image, text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            cv2.putText(image, text2, (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        
        return image