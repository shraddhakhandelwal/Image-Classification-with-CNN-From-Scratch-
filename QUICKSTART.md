# Quick Start Guide - CNN Image Classification

## 🚀 Quick Setup Instructions

### Step 1: Install Dependencies

```powershell
# Navigate to project directory
cd "c:\Users\Nagnath\New folder (11)"

# Install required packages
pip install -r requirements.txt
```

### Step 2: Run the Jupyter Notebook (Recommended)

```powershell
# Start Jupyter Notebook
jupyter notebook notebooks/cnn_image_classification.ipynb
```

Then execute all cells in the notebook to:
- Load CIFAR-10 dataset
- Build and train the CNN model
- Evaluate performance
- Generate visualizations

### Step 3: Alternative - Run Python Scripts

```powershell
# Train the model
cd src
python train.py

# Evaluate the trained model
python evaluate.py
```

### Step 4: View Results in Web Interface

```powershell
# Option 1: Open directly in browser
# Navigate to: web/index.html

# Option 2: Use Python HTTP server
python -m http.server 8000
# Then open: http://localhost:8000/web/index.html
```

## 📊 What Gets Generated

After running the training:

**Models/**
- `best_cnn_model.h5` - Trained model weights

**Results/**
- `training_history.json` - Training metrics
- `confusion_matrix.png` - Confusion matrix visualization
- `training_validation_curves.png` - Accuracy/Loss plots
- `per_class_accuracy.png` - Per-class performance
- `correct_predictions.png` - Sample correct predictions
- `incorrect_predictions.png` - Sample misclassifications

**Reports/**
- `model_summary.txt` - Model architecture details
- `classification_report.txt` - Precision/Recall/F1 metrics
- `final_report.txt` - Comprehensive analysis

## ⚙️ Customization

### Change Training Parameters

Edit in `src/train.py` or notebook:
```python
BATCH_SIZE = 64      # Adjust batch size
EPOCHS = 50          # Number of epochs
learning_rate = 0.001 # Learning rate
```

### Modify Model Architecture

Edit in `src/model.py`:
- Add more convolutional layers
- Change filter sizes
- Adjust dropout rates

## 🐛 Troubleshooting

**GPU not detected:**
```powershell
# Check TensorFlow GPU support
python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"
```

**Out of memory:**
- Reduce batch size to 32 or 16
- Close other applications

**Slow training:**
- Ensure GPU is being used (if available)
- Reduce number of epochs for testing

## 📚 Next Steps

1. ✅ Complete the notebook execution
2. ✅ Review the generated visualizations
3. ✅ Open the web interface
4. ✅ Read the final report
5. ✅ Experiment with different architectures

## 💡 Tips

- First run downloads CIFAR-10 (~170MB)
- Training takes 20-40 minutes on CPU, 5-10 minutes on GPU
- Web interface shows placeholder values until results are generated
- Save your work before making architecture changes

## 🎯 Expected Results

- Training Accuracy: ~90%
- Validation Accuracy: ~78-82%
- Test Accuracy: ~78-80%
- F1-Score: ~0.78-0.80

Happy Training! 🚀
