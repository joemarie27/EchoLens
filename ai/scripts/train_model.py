"""AI Model Training Script."""

import numpy as np
from pathlib import Path
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def create_sample_dataset():
    """Create sample training dataset."""
    logger.info("Creating sample gesture dataset...")
    
    # Create directories
    dataset_dir = Path("./ai/datasets/processed")
    dataset_dir.mkdir(parents=True, exist_ok=True)
    
    # Generate synthetic training data
    # In production, this would be collected from actual users
    num_samples = 1000
    num_landmarks = 21  # MediaPipe hand landmarks
    num_classes = 36  # 26 letters + 10 common words
    
    X = np.random.randn(num_samples, num_landmarks * 3)  # 3 coordinates per landmark
    y = np.random.randint(0, num_classes, num_samples)
    
    # Save to files
    np.save(str(dataset_dir / "X_train.npy"), X)
    np.save(str(dataset_dir / "y_train.npy"), y)
    
    logger.info(f"Created sample dataset with {num_samples} samples")
    

def train_gesture_model():
    """Train TensorFlow gesture recognition model."""
    try:
        import tensorflow as tf
        from tensorflow import keras
        from sklearn.model_selection import train_test_split
        from sklearn.preprocessing import StandardScaler
        
        logger.info("Starting model training...")
        
        # Load dataset
        dataset_dir = Path("./ai/datasets/processed")
        X = np.load(str(dataset_dir / "X_train.npy"))
        y = np.load(str(dataset_dir / "y_train.npy"))
        
        # Preprocess
        scaler = StandardScaler()
        X = scaler.fit_transform(X)
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )
        
        # Build model
        model = keras.Sequential([
            keras.layers.Dense(256, activation='relu', input_shape=(X.shape[1],)),
            keras.layers.Dropout(0.3),
            keras.layers.Dense(128, activation='relu'),
            keras.layers.Dropout(0.3),
            keras.layers.Dense(64, activation='relu'),
            keras.layers.Dense(36, activation='softmax')
        ])
        
        # Compile
        model.compile(
            optimizer=keras.optimizers.Adam(learning_rate=0.001),
            loss='sparse_categorical_crossentropy',
            metrics=['accuracy']
        )
        
        # Train
        logger.info("Training model...")
        history = model.fit(
            X_train, y_train,
            epochs=50,
            batch_size=32,
            validation_data=(X_test, y_test),
            verbose=1
        )
        
        # Evaluate
        test_loss, test_accuracy = model.evaluate(X_test, y_test)
        logger.info(f"Test Accuracy: {test_accuracy:.4f}")
        
        # Save model
        model_dir = Path("./models")
        model_dir.mkdir(parents=True, exist_ok=True)
        
        model.save(str(model_dir / "gesture_classifier.h5"))
        logger.info("Model saved to ./models/gesture_classifier.h5")
        
        # Convert to TensorFlow Lite
        converter = tf.lite.TFLiteConverter.from_keras_model(model)
        tflite_model = converter.convert()
        
        tflite_path = str(model_dir / "gesture_classifier.tflite")
        with open(tflite_path, 'wb') as f:
            f.write(tflite_model)
        
        logger.info(f"TensorFlow Lite model saved to {tflite_path}")
        
    except ImportError as e:
        logger.warning(f"TensorFlow not available: {e}. Skipping model training.")


if __name__ == "__main__":
    create_sample_dataset()
    train_gesture_model()
