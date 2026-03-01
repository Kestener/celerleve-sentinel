# Gemini Context: Celerleve Sentinel

Celerleve is a specialized framework for landslide detection and segmentation using satellite imagery (Sentinel-1/2). It uses YOLOv8 for computer vision and Streamlit for the user interface.

## Core Architecture

- **Object Detection & Segmentation**: Powered by Ultralytics YOLOv8. Weights are stored in `interface/inference_app/weights/`.
- **User Interface**: Streamlit-based web application located in `interface/inference_app/`.
- **Data Pipeline**: Satellite data collection from Copernicus/SentinelHub via `sentinelsat` and `sentinelhub` libraries.
- **Analysis**: Google Earth Engine integration for environmental context (e.g., precipitation).

## Key Directories

- `eda/`: Exploratory Data Analysis and Google Earth Engine scripts.
- `interface/inference_app/`: The production Streamlit application.
- `preprocessing/`: Satellite data acquisition and preprocessing notebooks.
- `training/`: Model training notebooks (YOLOv5/v8).

## Technical Standards

- **Language**: Python 3.9
- **Environment**: Managed via Conda (`cerlenv.yml`).
- **CV Framework**: Ultralytics YOLOv8.
- **Frontend**: Streamlit.
- **Data Sources**: Copernicus Open Access Hub (Sentinel-1/2), JAXA (Precipitation).

## Guidance for Gemini

1.  **Strict Adherence**: Always respect the Python 3.9 environment and dependencies defined in `cerlenv.yml`.
2.  **YOLOv8 Integration**: When modifying inference logic, ensure compatibility with `ultralytics` API.
3.  **Streamlit Patterns**: Use `interface/inference_app/settings.py` for path management and configuration constants.
4.  **Resource Awareness**: The project is optimized for low-resource environments; prioritize efficiency in any proposed code changes.
5.  **Data Handling**: Be cautious with large satellite imagery files; use existing preprocessing utilities in `preprocessing/` when possible.
