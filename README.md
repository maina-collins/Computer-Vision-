# Image Filtering and Analysis Toolkit (Group 4)
Simple interactive Streamlit app + core image processing modules.

## Run
1. Create a virtual environment (optional but recommended)
   python -m venv venv
   source venv/bin/activate  # or venv\Scripts\activate on Windows

2. Install dependencies
   pip install -r requirements.txt

3. Run the Streamlit app
   streamlit run app.py

## Contents
- img_toolkit/: core modules (filters, noise, denoise, edges, diffusion, freq, metrics)
- app.py: Streamlit interface (simple)