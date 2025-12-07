# Setup and Installation Guide

## System Requirements

### Hardware
- **CPU:** Multi-core processor (Intel i5/AMD Ryzen 5 or better)
- **RAM:** Minimum 8GB (16GB recommended)
- **Storage:** At least 2GB free space
- **GPU:** Optional but recommended (NVIDIA GPU with CUDA support)

### Software
- **Python:** 3.8 or higher
- **pip:** Latest version
- **Jupyter:** For notebook execution

## Installation Steps

### 1. Verify Python Installation

```powershell
python --version
# Should output: Python 3.8.x or higher
```

If Python is not installed, download from [python.org](https://www.python.org/downloads/)

### 2. Create Virtual Environment (Recommended)

```powershell
# Navigate to project directory
cd "c:\Users\Nagnath\New folder (11)"

# Create virtual environment
python -m venv venv

# Activate virtual environment
.\venv\Scripts\activate
```

### 3. Install Dependencies

```powershell
# Upgrade pip
python -m pip install --upgrade pip

# Install all required packages
pip install -r requirements.txt
```

This will install:
- TensorFlow 2.13+ (Deep Learning framework)
- Keras (High-level API)
- NumPy (Numerical computing)
- Matplotlib & Seaborn (Visualization)
- Scikit-learn (Metrics and utilities)
- Jupyter Notebook (Interactive environment)

### 4. Verify Installation

```powershell
# Test TensorFlow installation
python -c "import tensorflow as tf; print(f'TensorFlow Version: {tf.__version__}')"

# Check GPU availability
python -c "import tensorflow as tf; print(f'GPU Available: {len(tf.config.list_physical_devices(\"GPU\")) > 0}')"
```

## GPU Setup (Optional but Recommended)

### For NVIDIA GPUs:

1. **Install CUDA Toolkit** (11.8 recommended)
   - Download from: https://developer.nvidia.com/cuda-downloads

2. **Install cuDNN**
   - Download from: https://developer.nvidia.com/cudnn
   - Extract and copy files to CUDA installation directory

3. **Verify GPU Setup:**
```powershell
python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"
```

If GPU is detected, training will be significantly faster!

## Project Structure Setup

The project structure is already created:

```
image-classification-cnn/
├── notebooks/          ✓ Jupyter notebooks
├── src/               ✓ Python source code
├── web/               ✓ Web interface
├── models/            ✓ Saved models (empty initially)
├── results/           ✓ Training results (empty initially)
└── reports/           ✓ Analysis reports (empty initially)
```

## Running the Project

### Option 1: Jupyter Notebook (Recommended for Beginners)

```powershell
# Start Jupyter Notebook
jupyter notebook

# Browser will open automatically
# Navigate to: notebooks/cnn_image_classification.ipynb
# Click "Run All" or execute cells one by one
```

### Option 2: Python Scripts (Advanced Users)

```powershell
# Train the model
cd src
python train.py

# After training completes, evaluate
python evaluate.py
```

### Option 3: Web Interface

After training is complete:

```powershell
# Method 1: Open file directly
# Double-click: web/index.html

# Method 2: Use HTTP server
python -m http.server 8000
# Open browser: http://localhost:8000/web/index.html
```

## Troubleshooting

### Common Issues:

**1. Module not found error:**
```powershell
# Ensure virtual environment is activated
.\venv\Scripts\activate

# Reinstall requirements
pip install -r requirements.txt
```

**2. Out of memory during training:**
```python
# In train.py or notebook, reduce batch size:
BATCH_SIZE = 32  # or even 16
```

**3. Jupyter kernel not found:**
```powershell
# Install ipykernel
pip install ipykernel

# Add kernel to Jupyter
python -m ipykernel install --user --name=venv
```

**4. TensorFlow not using GPU:**
- Verify CUDA and cuDNN installation
- Check GPU driver is up to date
- TensorFlow 2.13+ requires CUDA 11.8

**5. Download stuck (CIFAR-10):**
- Check internet connection
- Dataset is ~170MB, may take time on slow connections
- Manually download from: https://www.cs.toronto.edu/~kriz/cifar.html

## Performance Expectations

### Training Time:
- **CPU only:** 30-45 minutes for 50 epochs
- **GPU (NVIDIA GTX 1060+):** 5-10 minutes for 50 epochs
- **GPU (NVIDIA RTX 3060+):** 3-5 minutes for 50 epochs

### Expected Accuracy:
- **Training:** ~90%
- **Validation:** ~78-82%
- **Test:** ~78-80%

## Customization Guide

### Change Dataset:
```python
# In data_loader.py, modify:
# keras.datasets.cifar10.load_data()
# To: keras.datasets.fashion_mnist.load_data()
# Or: keras.datasets.mnist.load_data()
```

### Modify Architecture:
```python
# In src/model.py, edit build_cnn_model():
# Add layers, change filters, adjust dropout, etc.
```

### Adjust Training:
```python
# In src/train.py:
BATCH_SIZE = 64      # Batch size
EPOCHS = 50          # Number of epochs
learning_rate = 0.001 # Learning rate
validation_split = 0.2 # Validation split
```

## Additional Resources

- **TensorFlow Documentation:** https://www.tensorflow.org/api_docs
- **Keras Guide:** https://keras.io/guides/
- **CIFAR-10 Info:** https://www.cs.toronto.edu/~kriz/cifar.html
- **Deep Learning Book:** https://www.deeplearningbook.org/

## Getting Help

If you encounter issues:

1. Check the troubleshooting section above
2. Review error messages carefully
3. Verify all dependencies are installed
4. Ensure Python version compatibility
5. Check system resources (RAM, disk space)

## Next Steps

Once setup is complete:

1. ✅ Run the Jupyter notebook
2. ✅ Review generated visualizations
3. ✅ Open web interface
4. ✅ Read model reports
5. ✅ Experiment with modifications

Happy Learning! 🎓🚀
