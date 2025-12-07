"""
CNN Model Architecture
Custom Convolutional Neural Network for Image Classification
"""

import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers, models


def build_cnn_model(input_shape=(32, 32, 3), num_classes=10):
    """
    Build a custom CNN architecture from scratch.
    
    Architecture:
    - 3 Convolutional blocks with increasing filters (32, 64, 128)
    - Each block: 2 Conv layers + MaxPooling + Dropout
    - Dense layers with Batch Normalization
    - Final softmax layer for classification
    
    Args:
        input_shape (tuple): Shape of input images (height, width, channels)
        num_classes (int): Number of output classes
    
    Returns:
        keras.Model: Compiled Keras model
    """
    
    model = models.Sequential([
        # Input layer
        layers.Input(shape=input_shape),
        
        # ============ Convolutional Block 1 ============
        # 32 filters, 3x3 kernel
        layers.Conv2D(32, (3, 3), activation='relu', padding='same', 
                     kernel_initializer='he_normal', name='conv1_1'),
        layers.Conv2D(32, (3, 3), activation='relu', padding='same',
                     kernel_initializer='he_normal', name='conv1_2'),
        layers.MaxPooling2D((2, 2), name='pool1'),
        layers.Dropout(0.25, name='dropout1'),
        
        # ============ Convolutional Block 2 ============
        # 64 filters, 3x3 kernel
        layers.Conv2D(64, (3, 3), activation='relu', padding='same',
                     kernel_initializer='he_normal', name='conv2_1'),
        layers.Conv2D(64, (3, 3), activation='relu', padding='same',
                     kernel_initializer='he_normal', name='conv2_2'),
        layers.MaxPooling2D((2, 2), name='pool2'),
        layers.Dropout(0.25, name='dropout2'),
        
        # ============ Convolutional Block 3 ============
        # 128 filters, 3x3 kernel
        layers.Conv2D(128, (3, 3), activation='relu', padding='same',
                     kernel_initializer='he_normal', name='conv3_1'),
        layers.MaxPooling2D((2, 2), name='pool3'),
        layers.Dropout(0.25, name='dropout3'),
        
        # ============ Fully Connected Layers ============
        layers.Flatten(name='flatten'),
        
        # Dense layer with 512 units
        layers.Dense(512, activation='relu', 
                    kernel_initializer='he_normal',
                    kernel_regularizer=tf.keras.regularizers.l2(0.001),
                    name='dense1'),
        layers.BatchNormalization(name='batch_norm'),
        layers.Dropout(0.5, name='dropout4'),
        
        # Output layer
        layers.Dense(num_classes, activation='softmax', name='output')
    ])
    
    return model


def compile_model(model, learning_rate=0.001):
    """
    Compile the model with optimizer and loss function.
    
    Args:
        model (keras.Model): Model to compile
        learning_rate (float): Learning rate for optimizer
    
    Returns:
        keras.Model: Compiled model
    """
    optimizer = keras.optimizers.Adam(learning_rate=learning_rate)
    
    model.compile(
        optimizer=optimizer,
        loss='categorical_crossentropy',
        metrics=['accuracy', 
                tf.keras.metrics.Precision(name='precision'),
                tf.keras.metrics.Recall(name='recall')]
    )
    
    return model


def get_model_summary(model, save_path=None):
    """
    Get model summary and optionally save to file.
    
    Args:
        model (keras.Model): Model to summarize
        save_path (str, optional): Path to save summary
    
    Returns:
        str: Model summary as string
    """
    summary_list = []
    model.summary(print_fn=lambda x: summary_list.append(x))
    summary_str = '\n'.join(summary_list)
    
    if save_path:
        with open(save_path, 'w') as f:
            f.write(summary_str)
    
    return summary_str


if __name__ == "__main__":
    # Example usage
    print("Building CNN Model...")
    model = build_cnn_model()
    model = compile_model(model)
    
    print("\nModel Summary:")
    print(get_model_summary(model))
    
    print(f"\nTotal Parameters: {model.count_params():,}")
