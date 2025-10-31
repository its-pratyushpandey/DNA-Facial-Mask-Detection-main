# DNA Facial Mask Detection

A Streamlit web application that detects whether a person is wearing a mask or not using deep learning.

## Features
- Upload images in JPG, JPEG, or PNG format
- Real-time mask detection
- User-friendly interface built with Streamlit

## Tech Stack
- **Python 3.13**
- **Streamlit** - Web interface
- **TensorFlow/Keras** - Deep learning framework
- **Pillow** - Image processing
- **NumPy** - Numerical computations

## Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup
1. Clone the repository:
```bash
git clone <repository-url>
cd DNA-Facial-Mask-Detection-main
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Local Development
Run the Streamlit app locally:
```bash
streamlit run app.py
```

The app will open in your default browser at `http://localhost:8501`

### Deployment

#### Render.com Deployment
This project is configured for deployment on Render.com using the included `render.yaml` file.

1. Push your code to GitHub
2. Connect your GitHub repository to Render
3. The `render.yaml` file will automatically configure the deployment

**Note:** Ensure the model file `mask_detector.h5` (approx 11MB) is included in your repository or accessible during deployment.

## Project Structure
```
DNA-Facial-Mask-Detection-main/
├── app.py                 # Main Streamlit application
├── mask_detector.h5       # Trained model (11.5 MB)
├── requirements.txt       # Python dependencies
├── render.yaml           # Render deployment config
├── Output/               # Sample outputs
│   ├── 50% Mask/
│   ├── NoMask/
│   └── withMask/
└── README.md            # This file
```

## Model Information
- **Input Size:** 224x224 pixels
- **Format:** H5 (Keras model format)
- **Prediction:** Binary classification (Mask / No Mask)

## Contributing
Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.

## License
[Add your license information here]
"# DNA-Facial-Mask-Detection-main" 
