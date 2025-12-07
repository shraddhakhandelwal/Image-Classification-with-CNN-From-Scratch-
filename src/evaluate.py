"""
Model Evaluation Script
Evaluate trained CNN model on test set and generate reports
"""

import os
import json
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
from tensorflow import keras

from data_loader import load_and_preprocess_cifar10


def load_trained_model(model_path='../models/best_cnn_model.h5'):
    """
    Load trained model from file.
    
    Args:
        model_path (str): Path to saved model
    
    Returns:
        keras.Model: Loaded model
    """
    print(f"Loading model from {model_path}...")
    model = keras.models.load_model(model_path)
    print("✓ Model loaded successfully!")
    return model


def evaluate_model(model, X_test, y_test, batch_size=64):
    """
    Evaluate model on test set.
    
    Args:
        model (keras.Model): Trained model
        X_test (np.array): Test images
        y_test (np.array): Test labels (one-hot)
        batch_size (int): Batch size for evaluation
    
    Returns:
        dict: Evaluation metrics
    """
    print("\nEvaluating model on test set...")
    results = model.evaluate(X_test, y_test, batch_size=batch_size, verbose=1)
    
    metrics = {
        'test_loss': float(results[0]),
        'test_accuracy': float(results[1]),
        'test_precision': float(results[2]),
        'test_recall': float(results[3])
    }
    
    # Calculate F1-score
    precision = metrics['test_precision']
    recall = metrics['test_recall']
    metrics['test_f1_score'] = 2 * (precision * recall) / (precision + recall)
    
    return metrics


def generate_predictions(model, X_test, batch_size=64):
    """
    Generate predictions for test set.
    
    Args:
        model (keras.Model): Trained model
        X_test (np.array): Test images
        batch_size (int): Batch size
    
    Returns:
        tuple: Predicted probabilities and classes
    """
    print("\nGenerating predictions...")
    y_pred_probs = model.predict(X_test, batch_size=batch_size, verbose=1)
    y_pred = np.argmax(y_pred_probs, axis=1)
    return y_pred_probs, y_pred


def plot_confusion_matrix(y_true, y_pred, class_names, save_path='../results/confusion_matrix.png'):
    """
    Plot confusion matrix.
    
    Args:
        y_true (np.array): True labels
        y_pred (np.array): Predicted labels
        class_names (list): List of class names
        save_path (str): Path to save plot
    """
    cm = confusion_matrix(y_true, y_pred)
    
    plt.figure(figsize=(12, 10))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues',
                xticklabels=class_names, yticklabels=class_names,
                cbar_kws={'label': 'Number of Predictions'},
                linewidths=0.5, linecolor='gray')
    plt.title('Confusion Matrix', fontsize=16, fontweight='bold', pad=20)
    plt.ylabel('True Label', fontsize=12, fontweight='bold')
    plt.xlabel('Predicted Label', fontsize=12, fontweight='bold')
    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.close()
    
    print(f"✓ Confusion matrix saved to {save_path}")


def calculate_per_class_accuracy(y_true, y_pred, class_names):
    """
    Calculate accuracy for each class.
    
    Args:
        y_true (np.array): True labels
        y_pred (np.array): Predicted labels
        class_names (list): List of class names
    
    Returns:
        dict: Per-class accuracy
    """
    per_class_acc = {}
    for i, class_name in enumerate(class_names):
        class_mask = (y_true == i)
        if np.sum(class_mask) > 0:
            class_acc = accuracy_score(y_true[class_mask], y_pred[class_mask])
            per_class_acc[class_name] = float(class_acc)
    
    return per_class_acc


def save_classification_report(y_true, y_pred, class_names, save_path='../reports/classification_report.txt'):
    """
    Generate and save classification report.
    
    Args:
        y_true (np.array): True labels
        y_pred (np.array): Predicted labels
        class_names (list): List of class names
        save_path (str): Path to save report
    """
    report = classification_report(y_true, y_pred, target_names=class_names, digits=4)
    
    with open(save_path, 'w') as f:
        f.write("="*70 + "\n")
        f.write("CLASSIFICATION REPORT\n")
        f.write("="*70 + "\n\n")
        f.write(report)
    
    print(f"✓ Classification report saved to {save_path}")
    print("\nClassification Report:")
    print("="*70)
    print(report)


def evaluate_and_report():
    """
    Main evaluation function.
    """
    print("="*70)
    print("CNN MODEL EVALUATION")
    print("="*70)
    
    # Load data
    print("\n1. Loading test data...")
    train_data, test_data, loader = load_and_preprocess_cifar10()
    X_test, y_test_categorical = test_data
    y_test = loader.y_test.flatten()
    
    # Load model
    print("\n2. Loading trained model...")
    model = load_trained_model()
    
    # Evaluate model
    print("\n3. Evaluating model...")
    metrics = evaluate_model(model, X_test, y_test_categorical)
    
    print("\n" + "="*70)
    print("Test Set Performance:")
    print("="*70)
    print(f"Accuracy:  {metrics['test_accuracy']:.4f} ({metrics['test_accuracy']*100:.2f}%)")
    print(f"Precision: {metrics['test_precision']:.4f}")
    print(f"Recall:    {metrics['test_recall']:.4f}")
    print(f"F1-Score:  {metrics['test_f1_score']:.4f}")
    print(f"Loss:      {metrics['test_loss']:.4f}")
    print("="*70)
    
    # Generate predictions
    print("\n4. Generating predictions...")
    y_pred_probs, y_pred = generate_predictions(model, X_test)
    
    # Plot confusion matrix
    print("\n5. Creating confusion matrix...")
    plot_confusion_matrix(y_test, y_pred, loader.class_names)
    
    # Calculate per-class accuracy
    print("\n6. Calculating per-class accuracy...")
    per_class_acc = calculate_per_class_accuracy(y_test, y_pred, loader.class_names)
    
    print("\nPer-Class Accuracy:")
    print("="*70)
    for class_name, acc in per_class_acc.items():
        print(f"{class_name:12s}: {acc:.4f} ({acc*100:.2f}%)")
    
    # Save classification report
    print("\n7. Generating classification report...")
    save_classification_report(y_test, y_pred, loader.class_names)
    
    # Save results summary
    print("\n8. Saving results summary...")
    results_summary = {
        'test_metrics': metrics,
        'per_class_accuracy': per_class_acc
    }
    
    os.makedirs('../results', exist_ok=True)
    with open('../results/evaluation_results.json', 'w') as f:
        json.dump(results_summary, f, indent=4)
    
    print("✓ Results summary saved to '../results/evaluation_results.json'")
    
    print("\n" + "="*70)
    print("✓ EVALUATION COMPLETED SUCCESSFULLY!")
    print("="*70)
    
    return metrics, per_class_acc


if __name__ == "__main__":
    # Create necessary directories
    os.makedirs('../results', exist_ok=True)
    os.makedirs('../reports', exist_ok=True)
    
    # Run evaluation
    metrics, per_class_acc = evaluate_and_report()
