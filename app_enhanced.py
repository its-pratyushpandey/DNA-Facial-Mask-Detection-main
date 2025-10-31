import streamlit as st
import tensorflow as tf
from tensorflow.keras.preprocessing import image
import numpy as np
from PIL import Image

# Page configuration
st.set_page_config(
    page_title="DNA Facial Mask Detection",
    page_icon="😷",
    layout="centered"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        padding: 2rem;
    }
    .stButton>button {
        width: 100%;
        background-color: #4CAF50;
        color: white;
        padding: 10px;
        border-radius: 5px;
    }
    </style>
""", unsafe_allow_html=True)

# Load the trained model with error handling
@st.cache_resource
def load_model():
    try:
        model = tf.keras.models.load_model("mask_detector.h5")
        return model, None
    except Exception as e:
        return None, str(e)

model, error = load_model()

# App title and description
st.title("😷 DNA Facial Mask Detection")
st.write("Upload an image to check whether the person is wearing a mask or not.")

if error:
    st.error(f"❌ Error loading model: {error}")
    st.info("Please ensure 'mask_detector.h5' is in the same directory as this app.")
    st.stop()
else:
    st.success("✅ Model loaded successfully!")

# Sidebar with information
with st.sidebar:
    st.header("ℹ️ About")
    st.write("""
    This application uses a deep learning model to detect whether a person in an image is wearing a mask.
    
    **How to use:**
    1. Upload an image (JPG, JPEG, or PNG)
    2. Wait for the prediction
    3. See the results!
    
    **Supported formats:**
    - JPG
    - JPEG
    - PNG
    
    **Max file size:** 5MB
    """)
    
    st.header("📊 Model Info")
    st.write("""
    - Input Size: 224x224 pixels
    - Format: H5 (Keras)
    - Type: Binary Classification
    """)

# File uploader
uploaded_file = st.file_uploader(
    "Choose an image...", 
    type=["jpg", "jpeg", "png"],
    help="Upload an image to detect mask presence"
)

if uploaded_file is not None:
    # Check file size (5MB limit)
    file_size = len(uploaded_file.getvalue())
    if file_size > 5 * 1024 * 1024:
        st.error("❌ File too large! Please upload an image under 5MB.")
        st.stop()
    
    try:
        # Display uploaded image
        img = Image.open(uploaded_file)
        
        # Create two columns for layout
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📷 Uploaded Image")
            st.image(img, use_container_width=True)
        
        with col2:
            st.subheader("🔍 Analysis")
            
            # Show loading spinner while processing
            with st.spinner("Analyzing image..."):
                # Preprocess the image for prediction
                img_resized = img.resize((224, 224))
                x = image.img_to_array(img_resized)
                x = np.expand_dims(x, axis=0)
                x = x / 255.0
                
                # Make prediction
                prediction = model.predict(x, verbose=0)
                confidence = float(prediction[0][0])
                
                # Determine result
                if confidence < 0.5:
                    result = "✅ Mask Detected"
                    result_class = "Wearing Mask"
                    mask_confidence = (1 - confidence) * 100
                    st.success(result)
                    st.metric("Confidence", f"{mask_confidence:.2f}%")
                else:
                    result = "❌ No Mask Detected"
                    result_class = "Not Wearing Mask"
                    no_mask_confidence = confidence * 100
                    st.error(result)
                    st.metric("Confidence", f"{no_mask_confidence:.2f}%")
                
                # Additional info
                st.info(f"**Classification:** {result_class}")
        
        # Show image details
        with st.expander("📋 Image Details"):
            st.write(f"- **Format:** {img.format}")
            st.write(f"- **Size:** {img.size[0]} x {img.size[1]} pixels")
            st.write(f"- **Mode:** {img.mode}")
            st.write(f"- **File Size:** {file_size / 1024:.2f} KB")
    
    except Exception as e:
        st.error(f"❌ Error processing image: {str(e)}")
        st.info("Please try uploading a different image.")

else:
    # Show placeholder when no image is uploaded
    st.info("👆 Please upload an image to get started")
    
    # Example section
    st.subheader("📸 Example Usage")
    st.write("""
    1. Take or select a photo with a person's face
    2. Upload it using the file uploader above
    3. The AI will analyze and tell you if a mask is detected
    4. You'll see the confidence level of the prediction
    """)

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: gray;'>"
    "DNA Facial Mask Detection | Powered by TensorFlow & Streamlit"
    "</div>",
    unsafe_allow_html=True
)
