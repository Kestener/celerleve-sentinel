from pathlib import Path
from PIL import Image

import streamlit as st
import torch

import settings
import helper

# Page contents
st.set_page_config(page_icon='📡', 
                   page_title='Landslide Detector')
st.title("📡 Landslide Path Detector")

st.markdown(
    """
Explore the capabilities of YOLO custom models to identify and analyze landslides in 
satellite and aerial images. This web application features two models for landslide 
detection: **Object detection** (bounding box) and **Instance segmentation** (object shape). 
The confidence threshold can be controlled with the slider, allowing you to fine-tune 
the results based on specific requirements. 
    """
)

st.sidebar.image('images/celerleve_logo_small.jpg')
st.sidebar.header("Model Settings")

# Model configuration
mlmodel_radio = st.sidebar.radio(
    "Select Task", 
    ['Detection', 'Segmentation'],
    help="Detection uses bounding boxes, Segmentation identifies the exact shape of landslides."
)

conf = float(st.sidebar.slider("Select confidence", 25, 100, 40, help="Confidence threshold for predictions")) / 100

if mlmodel_radio == 'Detection':
    model_path = Path(settings.DETECTION_MODEL)
else:
    model_path = Path(settings.SEGMENTATION_MODEL)

# Load model with caching
try:
    model = helper.load_model(model_path)
except Exception as ex:
    st.error(f"Unable to load model. Check the specified path: {model_path}")
    st.stop()

# Image source configuration
st.sidebar.header("Image configuration")
source_radio = st.sidebar.radio("Select Source", settings.SOURCES_LIST)

# Main UI layout
if source_radio == settings.IMAGE:
    source_img = st.sidebar.file_uploader(
        "Choose an image...", type=["jpg", "jpeg", "png", 'bmp', 'webp'])
    
    if source_img is None:
        col1, col2 = st.columns(2)
        with col1:
            st.image(str(settings.DEFAULT_IMAGE), caption='Sample Satellite Image')
        with col2:
            st.image(str(settings.DEFAULT_DETECT_IMAGE), caption='Detection Example')
    else:
        # Display uploaded image
        image = Image.open(source_img)
        st.image(image, caption='Uploaded Image', use_column_width=True)

        if st.sidebar.button('Run Inference'):
            with st.spinner("Analyzing image..."):
                with torch.no_grad():
                    res = model.predict(image, conf=conf)
                    boxes = res[0].boxes
                    res_plotted = res[0].plot(line_width=1, font_size=1)[:, :, ::-1]
                    st.image(res_plotted, caption='Detection Results', use_column_width=True)
                
                try:
                    with st.expander("Detection Details"):
                        if len(boxes) == 0:
                            st.info("No landslides detected with current confidence threshold.")
                        else:
                            for box in boxes:
                                st.code(f"Box coordinates (xywh): {box.xywh}")
                except Exception as ex:
                    st.warning("Prediction summary currently unavailable.")
else:
    st.info("Currently only 'Image' source is supported in this prototype.")

st.sidebar.markdown("---")
st.sidebar.info(
    "This is an open-source project. Contribute on [GitHub](https://github.com/Kestener/celerleve-sentinel)."
)
