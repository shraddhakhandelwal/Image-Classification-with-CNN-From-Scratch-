"""
Training Script for CNN Model
Main script to train the CNN model on CIFAR-10
"""

import os
import json
import numpy as np
from datetime import datetime
from tensorflow import keras
from tensorflow.keras import callbacks

from model import build_cnn_model, compile_model
from data_loader import load_and_preprocess_cifar10


def get_callbacks(model_save_path='../models/best_cnn_model.h5'):
    """
    Create training callbacks.
    
    Args:
        model_save_path (str): Path to save best model
    
    Returns:
        list: List of callbacks
    """
    callback_list = [
        # Save best model
        callbacks.ModelCheckpoint(
            filepath=model_save_path,
            monitor='val_accuracy',
            save_best_only=True,
            mode='max',
            verbose=1
        ),
        
        # Early stopping
        callbacks.EarlyStopping(
            monitor='val_loss',
            patience=10,
            restore_best_weights=True,
            verbose=1
        ),
        
        # Reduce learning rate on plateau
        callbacks.ReduceLROnPlateau(
            monitor='val_loss',
            factor=0.5,
            patience=5,
            min_lr=1e-7,
            verbose=1
        ),
        
        # CSV logger
        callbacks.CSVLogger(
            '../results/training_log.csv',
            append=False
        )
    ]
    
    return callback_list


def train_model(batch_size=64, epochs=50, validation_split=0.2):
    """
    Main training function.
    
    Args:
        batch_size (int): Batch size for training
        epochs (int): Maximum number of epochs
        validation_split (float): Fraction of data for validation
    
    Returns:
        tuple: Trained model and training history
    """
    print("="*70)
    print("CNN IMAGE CLASSIFICATION - TRAINING")
    print("="*70)
    
    # Load and preprocess data
    print("\n1. Loading and preprocessing data...")
    train_data, test_data, loader = load_and_preprocess_cifar10()
    X_train, y_train = train_data
    X_test, y_test = test_data
    
    # Create data generators
    print("\n2. Creating data generators...")
    train_datagen, test_datagen = loader.create_data_generators(validation_split)
    
    # Build and compile model
    print("\n3. Building model...")
    model = build_cnn_model()
    model = compile_model(model, learning_rate=0.001)
    
    print("\nModel Summary:")
    model.summary()
    
    # Setup callbacks
    print("\n4. Setting up callbacks...")
    callback_list = get_callbacks()
    
    # Training configuration
    print("\n5. Training Configuration:")
    print(f"   Batch Size: {batch_size}")
    print(f"   Maximum Epochs: {epochs}")
    print(f"   Validation Split: {validation_split * 100}%")
    print(f"   Training Samples: {int(len(X_train) * (1 - validation_split))}")
    print(f"   Validation Samples: {int(len(X_train) * validation_split)}")
    
    # Train model
    print("\n6. Starting training...")
    print("="*70)
    
    history = model.fit(
        train_datagen.flow(X_train, y_train, 
                          batch_size=batch_size, 
                          subset='training'),
        validation_data=train_datagen.flow(X_train, y_train,
                                           batch_size=batch_size, 
                                           subset='validation'),
        epochs=epochs,
        callbacks=callback_list,
        verbose=1
    )
    
    print("\n" + "="*70)
    print("✓ Training Completed!")
    print("="*70)
    
    # Save training history
    history_dict = {
        'accuracy': [float(x) for x in history.history['accuracy']],
        'val_accuracy': [float(x) for x in history.history['val_accuracy']],
        'loss': [float(x) for x in history.history['loss']],
        'val_loss': [float(x) for x in history.history['val_loss']]
    }
    
    os.makedirs('../results', exist_ok=True)
    with open('../results/training_history.json', 'w') as f:
        json.dump(history_dict, f, indent=4)
    
    print("\n✓ Training history saved to '../results/training_history.json'")
    
    # Print final results
    final_train_acc = history.history['accuracy'][-1]
    final_val_acc = history.history['val_accuracy'][-1]
    best_val_acc = max(history.history['val_accuracy'])
    
    print("\nTraining Summary:")
    print(f"  Final Training Accuracy:   {final_train_acc:.4f} ({final_train_acc*100:.2f}%)")
    print(f"  Final Validation Accuracy: {final_val_acc:.4f} ({final_val_acc*100:.2f}%)")
    print(f"  Best Validation Accuracy:  {best_val_acc:.4f} ({best_val_acc*100:.2f}%)")
    
    return model, history


if __name__ == "__main__":
    # Set random seeds for reproducibility
    np.random.seed(42)
    import tensorflow as tf
    tf.random.set_seed(42)
    
    # Create necessary directories
    os.makedirs('../models', exist_ok=True)
    os.makedirs('../results', exist_ok=True)
    os.makedirs('../reports', exist_ok=True)
    
    # Train model
    trained_model, training_history = train_model(
        batch_size=64,
        epochs=50,
        validation_split=0.2
    )
    
    print("\n" + "="*70)
    print("All training tasks completed successfully!")
    print("="*70)
