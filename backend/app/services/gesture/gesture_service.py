"""Gesture recognition and translation service."""

import numpy as np
from typing import List, Tuple, Optional
import time


class GestureService:
    """Service for gesture recognition and translation."""

    def __init__(self):
        """Initialize gesture service."""
        # This will be populated with the actual TensorFlow model
        self.model = None
        self.gesture_labels = self._initialize_gesture_labels()

    def _initialize_gesture_labels(self) -> dict:
        """Initialize gesture label mappings."""
        # ASL alphabet mapping
        asl_alphabet = {
            0: 'A', 1: 'B', 2: 'C', 3: 'D', 4: 'E',
            5: 'F', 6: 'G', 7: 'H', 8: 'I', 9: 'J',
            10: 'K', 11: 'L', 12: 'M', 13: 'N', 14: 'O',
            15: 'P', 16: 'Q', 17: 'R', 18: 'S', 19: 'T',
            20: 'U', 21: 'V', 22: 'W', 23: 'X', 24: 'Y',
            25: 'Z'
        }
        
        # Common words/phrases mapping
        common_words = {
            26: 'hello',
            27: 'thank_you',
            28: 'please',
            29: 'yes',
            30: 'no',
            31: 'good',
            32: 'bad',
            33: 'friend',
            34: 'help',
            35: 'sorry'
        }
        
        return {**asl_alphabet, **common_words}

    def extract_landmarks(
        self,
        landmarks: List[List[float]]
    ) -> np.ndarray:
        """Extract and normalize hand landmarks."""
        # Convert to numpy array
        landmarks_array = np.array(landmarks)
        
        # Normalize landmarks to [-1, 1] range
        min_vals = landmarks_array.min(axis=0)
        max_vals = landmarks_array.max(axis=0)
        
        normalized = 2 * (landmarks_array - min_vals) / (max_vals - min_vals + 1e-6) - 1
        
        return normalized.flatten()

    def predict_gesture(
        self,
        landmarks: List[List[float]]
    ) -> Tuple[str, float]:
        """Predict gesture from hand landmarks."""
        # Extract and normalize landmarks
        features = self.extract_landmarks(landmarks)
        
        # Mock prediction (in production, use actual ML model)
        # For now, return a confident prediction based on simple heuristics
        
        # Calculate hand size
        landmarks_array = np.array(landmarks)
        hand_size = np.max(landmarks_array[:, :2].max(axis=0) - landmarks_array[:, :2].min(axis=0))
        
        # Simple heuristic-based prediction
        if hand_size < 0.3:
            prediction_id = 0  # 'A'
            confidence = 0.85
        elif 0.3 <= hand_size < 0.6:
            prediction_id = 7  # 'H'
            confidence = 0.78
        else:
            prediction_id = 22  # 'W'
            confidence = 0.72
        
        gesture_name = self.gesture_labels.get(prediction_id, 'unknown')
        
        return gesture_name, confidence

    def smooth_predictions(
        self,
        current_prediction: str,
        previous_prediction: Optional[str],
        confidence: float,
        smoothing_factor: float = 0.8
    ) -> str:
        """Smooth predictions over time to reduce jitter."""
        if previous_prediction is None:
            return current_prediction
        
        # If confidence is low, use previous prediction
        if confidence < 0.6:
            return previous_prediction
        
        # Otherwise use current prediction
        return current_prediction

    def get_suggestions(
        self,
        prediction: str,
        confidence: float
    ) -> List[str]:
        """Get alternative suggestions for prediction."""
        if confidence > 0.9:
            return []  # Very confident, no alternatives needed
        
        # Return alternative characters/words
        suggestions = []
        if len(prediction) == 1:
            # For single letters, suggest nearby letters
            suggestions = ['B', 'H', 'P']  # Common similar gestures
        
        return suggestions[:3]

    def combine_predictions_into_text(
        self,
        predictions: List[Tuple[str, float]]
    ) -> str:
        """Combine individual gesture predictions into coherent text."""
        text_parts = []
        
        for prediction, confidence in predictions:
            if confidence > 0.6:
                text_parts.append(prediction)
        
        # Join into text
        text = ''.join(text_parts)
        
        # Apply simple autocorrect
        text = self._apply_autocorrect(text)
        
        return text

    def _apply_autocorrect(self, text: str) -> str:
        """Apply autocorrect to translated text."""
        # Simple autocorrect mapping
        corrections = {
            'THG': 'THE',
            'HELLP': 'HELP',
            'TNAK': 'THANK',
        }
        
        for typo, correction in corrections.items():
            text = text.replace(typo, correction)
        
        return text
