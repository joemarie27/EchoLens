"""MediaPipe hand detection utilities."""

import cv2
import numpy as np
import mediapipe as mp
from typing import List, Tuple, Optional


class HandDetector:
    """Hand detection using MediaPipe."""
    
    def __init__(self, max_hands: int = 2, confidence: float = 0.7):
        """Initialize hand detector."""
        self.max_hands = max_hands
        self.confidence = confidence
        
        # Initialize MediaPipe
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=max_hands,
            min_detection_confidence=confidence,
            min_tracking_confidence=confidence
        )
        self.mp_drawing = mp.solutions.drawing_utils
    
    def detect(self, frame: np.ndarray) -> Tuple[List, np.ndarray]:
        """Detect hands in frame."""
        # Convert BGR to RGB
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        # Detect hands
        results = self.hands.process(rgb_frame)
        
        landmarks_list = []
        if results.multi_hand_landmarks:
            for landmarks in results.multi_hand_landmarks:
                landmarks_list.append(
                    [[l.x, l.y, l.z] for l in landmarks.landmark]
                )
        
        return landmarks_list, results
    
    def draw_landmarks(self, frame: np.ndarray, results) -> np.ndarray:
        """Draw hand landmarks on frame."""
        if results.multi_hand_landmarks:
            for landmarks in results.multi_hand_landmarks:
                self.mp_drawing.draw_landmarks(
                    frame,
                    landmarks,
                    self.mp_hands.HAND_CONNECTIONS
                )
        
        return frame


if __name__ == "__main__":
    detector = HandDetector()
    print("Hand detector initialized successfully")
