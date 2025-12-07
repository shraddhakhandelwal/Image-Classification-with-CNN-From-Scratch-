"""
Installation Verification Script
Run this to verify all dependencies are correctly installed
"""

import sys
import importlib

print("=" * 70)
print("CNN Image Classification - Installation Verification")
print("=" * 70)
print()

# Required packages
packages = {
    'tensorflow': 'TensorFlow',
    'keras': 'Keras',
    'numpy': 'NumPy',
    'pandas': 'Pandas',
    'matplotlib': 'Matplotlib',
    'seaborn': 'Seaborn',
    'sklearn': 'Scikit-learn',
    'PIL': 'Pillow',
    'cv2': 'OpenCV',
    'jupyter': 'Jupyter',
}

print("Checking installed packages...")
print("-" * 70)

all_installed = True
for package, name in packages.items():
    try:
        module = importlib.import_module(package)
        version = getattr(module, '__version__', 'unknown')
        print(f"✓ {name:20s} : {version}")
    except ImportError:
        print(f"✗ {name:20s} : NOT INSTALLED")
        all_installed = False

print("-" * 70)
print()

# Check Python version
print("Python Version:")
print(f"  {sys.version}")
print()

# Check TensorFlow GPU
try:
    import tensorflow as tf
    print("TensorFlow GPU Check:")
    gpus = tf.config.list_physical_devices('GPU')
    if gpus:
        print(f"  ✓ {len(gpus)} GPU(s) detected:")
        for gpu in gpus:
            print(f"    - {gpu.name}")
    else:
        print("  ⚠ No GPU detected (CPU training will be slower)")
    print()
except Exception as e:
    print(f"  ✗ Error checking GPU: {e}")
    print()

# Summary
print("=" * 70)
if all_installed:
    print("✓ All dependencies are correctly installed!")
    print("=" * 70)
    print()
    print("Next Steps:")
    print("1. Run: jupyter notebook notebooks/cnn_image_classification.ipynb")
    print("2. Or run: python src/train.py")
    print()
else:
    print("✗ Some dependencies are missing!")
    print("=" * 70)
    print()
    print("Please run: pip install -r requirements.txt")
    print()

# Test imports from src
print("Testing project modules...")
print("-" * 70)

sys.path.insert(0, 'src')

try:
    from model import build_cnn_model, compile_model
    print("✓ src.model imported successfully")
except ImportError as e:
    print(f"✗ Failed to import src.model: {e}")

try:
    from data_loader import CIFAR10DataLoader
    print("✓ src.data_loader imported successfully")
except ImportError as e:
    print(f"✗ Failed to import src.data_loader: {e}")

print("-" * 70)
print()

print("=" * 70)
print("Verification Complete!")
print("=" * 70)
