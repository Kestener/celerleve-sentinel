import base64
from io import BytesIO
from pathlib import Path
from typing import Union

import streamlit as st
from ultralytics import YOLO
from PIL import Image


@st.cache_resource
def load_model(model_path: Union[str, Path]) -> YOLO:
    """Loads a YOLO model from a given path."""
    model = YOLO(model_path)
    return model


def get_image_download_link(img: Image.Image, filename: str, text: str, format: str = "JPEG") -> str:
    """Generates a link to download the image."""
    buffered = BytesIO()
    img.save(buffered, format=format)
    img_str = base64.b64encode(buffered.getvalue()).decode()
    href = f'<a href="data:image/{format.lower()};base64,{img_str}" download="{filename}">{text}</a>'
    return href