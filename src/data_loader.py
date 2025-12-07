"""
Data Loading and Preprocessing Module
Handles loading CIFAR-10 dataset and data augmentation
"""

import numpy as np
from tensorflow import keras
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.utils import to_categorical


class CIFAR10DataLoader:
    """
    DataLoader class for CIFAR-10 dataset.
    """
    
    def __init__(self):
        """Initialize the data loader."""
        self.class_names = ['Airplane', 'Automobile', 'Bird', 'Cat', 'Deer', 
                           'Dog', 'Frog', 'Horse', 'Ship', 'Truck']
        self.num_classes = 10
        self.image_shape = (32, 32, 3)
        
        # Initialize data variables
        self.X_train = None
        self.y_train = None
        self.X_test = None
        self.y_test = None
        self.X_train_normalized = None
        self.y_train_categorical = None
        self.X_test_normalized = None
        self.y_test_categorical = None
    
    def load_data(self):
        """
        Load CIFAR-10 dataset from Keras.
        
        Returns:
            tuple: Training and test data
        """
        print("Loading CIFAR-10 dataset...")
        (self.X_train, self.y_train), (self.X_test, self.y_test) = keras.datasets.cifar10.load_data()
        
        print(f"✓ Training samples: {self.X_train.shape[0]}")
        print(f"✓ Test samples: {self.X_test.shape[0]}")
        print(f"✓ Image shape: {self.X_train.shape[1:]}")
        
        return (self.X_train, self.y_train), (self.X_test, self.y_test)
    
    def preprocess_data(self):
        """
        Preprocess the data: normalize and convert labels to categorical.
        
        Returns:
            tuple: Preprocessed training and test data
        """
        print("\nPreprocessing data...")
        
        # Normalize pixel values to [0, 1]
        self.X_train_normalized = self.X_train.astype('float32') / 255.0
        self.X_test_normalized = self.X_test.astype('float32') / 255.0
        
        # Convert labels to categorical (one-hot encoding)
        self.y_train_categorical = to_categorical(self.y_train, num_classes=self.num_classes)
        self.y_test_categorical = to_categorical(self.y_test, num_classes=self.num_classes)
        
        print(f"✓ Normalized training data shape: {self.X_train_normalized.shape}")
        print(f"✓ Normalized test data shape: {self.X_test_normalized.shape}")
        print(f"✓ One-hot encoded labels shape: {self.y_train_categorical.shape}")
        
        return (self.X_train_normalized, self.y_train_categorical), \
               (self.X_test_normalized, self.y_test_categorical)
    
    def create_data_generators(self, validation_split=0.2):
        """
        Create data generators with augmentation for training.
        
        Args:
            validation_split (float): Fraction of training data to use for validation
        
        Returns:
            tuple: Training and validation data generators
        """
        print("\nCreating data generators with augmentation...")
        
        # Training data generator with augmentation
        train_datagen = ImageDataGenerator(
            rotation_range=15,
            width_shift_range=0.1,
            height_shift_range=0.1,
            horizontal_flip=True,
            zoom_range=0.1,
            validation_split=validation_split
        )
        
        # Test data generator (no augmentation)
        test_datagen = ImageDataGenerator()
        
        print(f"✓ Data augmentation configured")
        print(f"✓ Validation split: {validation_split * 100}%")
        
        return train_datagen, test_datagen
    
    def get_class_distribution(self):
        """
        Get class distribution in training set.
        
        Returns:
            dict: Class names and their counts
        """
        unique, counts = np.unique(self.y_train, return_counts=True)
        distribution = {self.class_names[i]: int(counts[i]) for i in range(len(unique))}
        return distribution
    
    def get_sample_images(self, num_samples=10):
        """
        Get sample images from each class.
        
        Args:
            num_samples (int): Number of samples per class
        
        Returns:
            dict: Dictionary with class names and sample images
        """
        samples = {}
        for i in range(self.num_classes):
            class_indices = np.where(self.y_train == i)[0]
            sample_indices = np.random.choice(class_indices, size=num_samples, replace=False)
            samples[self.class_names[i]] = self.X_train[sample_indices]
        
        return samples


def load_and_preprocess_cifar10():
    """
    Convenience function to load and preprocess CIFAR-10 data.
    
    Returns:
        tuple: Preprocessed data and data loader object
    """
    loader = CIFAR10DataLoader()
    loader.load_data()
    train_data, test_data = loader.preprocess_data()
    
    return train_data, test_data, loader


if __name__ == "__main__":
    # Example usage
    print("="*60)
    print("CIFAR-10 Data Loader Test")
    print("="*60)
    
    loader = CIFAR10DataLoader()
    loader.load_data()
    loader.preprocess_data()
    
    print("\n" + "="*60)
    print("Class Distribution:")
    print("="*60)
    distribution = loader.get_class_distribution()
    for class_name, count in distribution.items():
        print(f"{class_name:12s}: {count:5d} images")
    
    print("\n✓ Data loader test completed successfully!")
