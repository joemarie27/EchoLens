"""Gesture recognition model."""

import numpy as np
import os
from typing import Tuple, List, Optional

# Try to import TensorFlow, but make it optional
try:
    import tensorflow as tf
    TF_AVAILABLE = True
except ImportError:
    TF_AVAILABLE = False


class GestureModel:
    """TensorFlow-based gesture recognition model."""

    def __init__(self, model_path: str = None, lite_model_path: str = None):
        """Initialize gesture model."""
        self.model_path = model_path
        self.lite_model_path = lite_model_path
        self.model = None
        self.lite_interpreter = None
        self.gesture_labels = self._load_gesture_labels()
        
        # Try to load model
        if TF_AVAILABLE:
            self._load_model()

    def _load_gesture_labels(self) -> dict:
        """Load gesture label mappings."""
        labels = {}
        
        # ASL Alphabet (26 letters)
        alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
        for i, letter in enumerate(alphabet):
            labels[i] = letter
        
        # Common words/phrases (offset by 26)
        common_gestures = {
            26: 'HELLO',
            27: 'THANK_YOU',
            28: 'PLEASE',
            29: 'YES',
            30: 'NO',
            31: 'GOOD',
            32: 'BAD',
            33: 'FRIEND',
            34: 'HELP',
            35: 'SORRY'
        }
        
        labels.update(common_gestures)
        return labels

    def _load_model(self):
        """Load TensorFlow model."""
        if not TF_AVAILABLE:
            return
        
        try:
            if self.model_path and os.path.exists(self.model_path):
                self.model = tf.keras.models.load_model(self.model_path)
            
            if self.lite_model_path and os.path.exists(self.lite_model_path):
                self.lite_interpreter = tf.lite.Interpreter(self.lite_model_path)
                self.lite_interpreter.allocate_tensors()
        except Exception as e:
            print(f"Error loading model: {e}")

    def preprocess_landmarks(self, landmarks: List[List[float]]) -> np.ndarray:
        """Preprocess hand landmarks for model input."""
        # Convert to numpy array
        landmarks_array = np.array(landmarks, dtype=np.float32)
        
        # Normalize to [-1, 1]
        min_vals = landmarks_array.min(axis=0)
        max_vals = landmarks_array.max(axis=0)
        
        normalized = 2 * (landmarks_array - min_vals) / (max_vals - min_vals + 1e-6) - 1
        
        # Flatten to 1D array (63 values for 21 landmarks with x, y, z)
        features = normalized.flatten()
        
        return features.reshape(1, -1)

    def predict(
        self,
        landmarks: List[List[float]],
        use_lite: bool = False
    ) -> Tuple[str, float]:
        """Predict gesture from landmarks."""
        try:
            # Preprocess landmarks
            features = self.preprocess_landmarks(landmarks)
            
            # Use TensorFlow Lite if specified
            if use_lite and self.lite_interpreter:
                return self._predict_lite(features)
            
            # Use full model if available
            if self.model:
                return self._predict_full(features)
            
            # Fallback: simple heuristic-based prediction
            return self._predict_heuristic(landmarks)
        
        except Exception as e:
            print(f"Error predicting gesture: {e}")
            return "UNKNOWN", 0.0

    def _predict_full(self, features: np.ndarray) -> Tuple[str, float]:
        """Predict using full TensorFlow model."""
        predictions = self.model.predict(features, verbose=0)
        
        # Get top prediction
        pred_idx = np.argmax(predictions[0])
        confidence = float(predictions[0][pred_idx])
        
        gesture_name = self.gesture_labels.get(pred_idx, "UNKNOWN")
        
        return gesture_name, confidence

    def _predict_lite(self, features: np.ndarray) -> Tuple[str, float]:
        """Predict using TensorFlow Lite model."""
        input_details = self.lite_interpreter.get_input_details()
        output_details = self.lite_interpreter.get_output_details()
        
        # Set input
        self.lite_interpreter.set_tensor(
            input_details[0]['index'],
            features.astype(np.float32)
        )
        
        # Run inference
        self.lite_interpreter.invoke()
        
        # Get output
        output_data = self.lite_interpreter.get_tensor(output_details[0]['index'])
        
        # Get top prediction
        pred_idx = np.argmax(output_data[0])
        confidence = float(output_data[0][pred_idx])
        
        gesture_name = self.gesture_labels.get(pred_idx, "UNKNOWN")
        
        return gesture_name, confidence

    def _predict_heuristic(
        self,
        landmarks: List[List[float]]
    ) -> Tuple[str, float]:
        """Fallback heuristic-based prediction."""
        landmarks_array = np.array(landmarks)
        
        # Calculate hand size
        min_coords = landmarks_array.min(axis=0)
        max_coords = landmarks_array.max(axis=0)
        hand_size = np.max(max_coords[:2] - min_coords[:2])
        
        # Calculate hand spread
        palm_points = landmarks_array[[0, 5, 9, 13, 17], :2]
        spread = np.max(palm_points.max(axis=0) - palm_points.min(axis=0))
        
        # Simple prediction based on hand geometry
        if spread > 0.5 and hand_size > 0.4:
            return "OPEN_HAND", 0.72
        elif spread < 0.3 and hand_size < 0.2:
            return "FIST", 0.68
        else:
            return "NEUTRAL", 0.65

    def get_model_info(self) -> dict:
        """Get model information."""
        return {
            "model_loaded": self.model is not None,
            "lite_model_loaded": self.lite_interpreter is not None,
            "num_classes": len(self.gesture_labels),
            "supported_gestures": self.gesture_labels
        }
