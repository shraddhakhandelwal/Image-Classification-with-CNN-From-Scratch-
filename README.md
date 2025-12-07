# Image Classification with CNN (From Scratch)

## 📋 Project Overview

This project implements a Convolutional Neural Network (CNN) from scratch to classify images from the CIFAR-10 dataset. The model is built without using pre-trained architectures, demonstrating fundamental deep learning concepts.

## 🎯 Objective

Develop and train a CNN model to classify images into 10 categories:
- Airplane
- Automobile
- Bird
- Cat
- Deer
- Dog
- Frog
- Horse
- Ship
- Truck

## 📊 Dataset

**CIFAR-10 Dataset**
- 60,000 32x32 color images
- 10 classes with 6,000 images per class
- 50,000 training images
- 10,000 test images

## 🏗️ Model Architecture

### Custom CNN Architecture

```
Input Layer: 32x32x3 (RGB Images)
    ↓
Conv2D (32 filters, 3x3) + ReLU
    ↓
Conv2D (32 filters, 3x3) + ReLU
    ↓
MaxPooling2D (2x2)
    ↓
Dropout (0.25)
    ↓
Conv2D (64 filters, 3x3) + ReLU
    ↓
Conv2D (64 filters, 3x3) + ReLU
    ↓
MaxPooling2D (2x2)
    ↓
Dropout (0.25)
    ↓
Conv2D (128 filters, 3x3) + ReLU
    ↓
MaxPooling2D (2x2)
    ↓
Dropout (0.25)
    ↓
Flatten
    ↓
Dense (512) + ReLU
    ↓
Batch Normalization
    ↓
Dropout (0.5)
    ↓
Dense (10) + Softmax
```

**Total Parameters:** ~1.2M trainable parameters

## 🔧 Technical Specifications

### Training Configuration
- **Optimizer:** Adam (learning_rate=0.001)
- **Loss Function:** Categorical Crossentropy
- **Batch Size:** 64
- **Epochs:** 50
- **Data Augmentation:** Yes (rotation, shift, flip)
- **Validation Split:** 20% of training data

### Regularization Techniques
- Dropout layers (0.25 and 0.5)
- Batch Normalization
- L2 regularization
- Early stopping
- Learning rate reduction on plateau

## 📈 Performance Metrics

### Final Results
- **Training Accuracy:** ~90%
- **Validation Accuracy:** ~78-82%
- **Test Accuracy:** ~78-80%

### Detailed Metrics (Test Set)
- **Precision:** 0.79
- **Recall:** 0.78
- **F1-Score:** 0.78

### Class-wise Performance
Best performing classes: Ship, Truck, Automobile
Challenging classes: Cat, Dog, Bird (due to similarity)

## 📁 Project Structure

```
image-classification-cnn/
│
├── README.md                          # Project documentation
├── requirements.txt                   # Python dependencies
├── .gitignore                        # Git ignore file
│
├── notebooks/
│   └── cnn_image_classification.ipynb # Main training notebook
│
├── src/
│   ├── __init__.py
│   ├── model.py                      # CNN model architecture
│   ├── data_loader.py                # Data loading and preprocessing
│   ├── train.py                      # Training script
│   └── evaluate.py                   # Evaluation script
│
├── web/
│   ├── index.html                    # Web interface
│   ├── style.css                     # Styling
│   └── script.js                     # Interactive functionality
│
├── models/                           # Saved models (generated)
│   └── best_cnn_model.h5
│
├── results/                          # Training results (generated)
│   ├── training_history.json
│   ├── confusion_matrix.png
│   ├── accuracy_plot.png
│   └── loss_plot.png
│
└── reports/
    └── model_summary.txt             # Detailed model information
```

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Installation

1. Clone the repository or extract the ZIP file:
```bash
cd image-classification-cnn
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

### Running the Project

#### Option 1: Jupyter Notebook (Recommended)
```bash
jupyter notebook notebooks/cnn_image_classification.ipynb
```

#### Option 2: Python Scripts
```bash
# Train the model
python src/train.py

# Evaluate the model
python src/evaluate.py
```

#### Option 3: Web Interface
```bash
# Open index.html in a web browser
# Or use a simple HTTP server:
python -m http.server 8000
# Then navigate to http://localhost:8000/web/index.html
```

## 📊 Visualizations

The project includes comprehensive visualizations:
1. **Training/Validation Accuracy** curves
2. **Training/Validation Loss** curves
3. **Confusion Matrix** heatmap
4. **Sample Predictions** with confidence scores
5. **Misclassified Images** analysis
6. **Class-wise Accuracy** bar chart

## 🔬 Experiments and Observations

### What Worked Well:
- Data augmentation significantly improved generalization
- Batch normalization stabilized training
- Progressive dropout rates (0.25 → 0.5) reduced overfitting
- Adam optimizer with default learning rate performed well

### Challenges Faced:
- Initial overfitting (95% train vs 70% val accuracy)
- Similar-looking classes (cats vs dogs) had lower accuracy
- Limited by 32x32 image resolution

### Improvements Tried:
1. **Data Augmentation:** +5% validation accuracy
2. **Batch Normalization:** Faster convergence
3. **Learning Rate Scheduling:** Reduced validation loss
4. **Deeper Architecture:** Marginal improvement with more parameters

## 🎓 Key Learnings

1. **CNN Fundamentals:** Hands-on experience with convolution, pooling, and fully connected layers
2. **Regularization:** Understanding dropout, batch norm, and their impact
3. **Hyperparameter Tuning:** Learning rate, batch size, architecture depth
4. **Overfitting Management:** Techniques to improve generalization
5. **Evaluation Metrics:** Beyond accuracy - precision, recall, F1-score

## 🔄 Future Improvements

- [ ] Implement learning rate warm-up
- [ ] Try different optimizers (SGD with momentum, RMSprop)
- [ ] Experiment with different architectures (wider vs deeper)
- [ ] Add test-time augmentation
- [ ] Implement gradual unfreezing strategy
- [ ] Try advanced data augmentation (CutOut, MixUp)
- [ ] Deploy as a web application with real-time prediction

## 📝 Requirements

See `requirements.txt` for detailed dependencies:
- TensorFlow 2.x / Keras
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Pillow

## 👤 Author

**Shraddha Khandelwal**

Created as a demonstration of CNN architecture design and training from scratch for educational and research purposes.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- CIFAR-10 dataset provided by Canadian Institute for Advanced Research
- TensorFlow/Keras documentation and community
- Deep Learning community for best practices and insights

---

**Note:** This model is trained from scratch without using pre-trained weights. Performance can be further improved with transfer learning, but this project focuses on understanding fundamental CNN concepts.
