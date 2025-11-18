from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT

# Create a new Word document
doc = Document()

# Cover Page
doc.add_heading("Image Filtering and Analysis Toolkit", level=1).alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
doc.add_paragraph("Course: Computer Vision").alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
doc.add_paragraph("Instructor: Mr. Andrew Yotui").alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
doc.add_paragraph("Institution: Zetech University").alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
doc.add_paragraph("Group Members:\n- Collins Maina – BCS-03-0001/2025\n- Geoffrey Wanene – BCS-03-0006/2025").alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
doc.add_paragraph("Date of Submission: 4th November 2025").alignment = WD_PARAGRAPH_ALIGNMENT.CENTER

doc.add_page_break()

# Abstract
doc.add_heading("Abstract", level=2)
doc.add_paragraph(
    "This project presents an Image Filtering and Analysis Toolkit developed as part of the Computer Vision course. "
    "The toolkit provides an interactive environment for experimenting with various image processing operations such as "
    "filtering, noise addition and removal, edge detection, anisotropic diffusion, and frequency domain visualization. "
    "It is designed using Python, OpenCV, NumPy, and Streamlit, allowing users to easily visualize and understand how "
    "different techniques affect image quality and structure."
)

# Introduction
doc.add_heading("Introduction", level=2)
doc.add_paragraph(
    "Image filtering and analysis are essential parts of computer vision, helping computers interpret visual information. "
    "Filtering techniques modify images to highlight or suppress specific details, while edge detection and diffusion methods "
    "assist in feature extraction and noise reduction. This toolkit combines several such operations into an interactive application, "
    "helping users visualize the concepts of convolution, noise models, image gradients, and frequency transformations."
)

# System Overview
doc.add_heading("System Overview", level=2)
doc.add_paragraph(
    "The Image Filtering and Analysis Toolkit was built in Python using Streamlit for the interface and OpenCV for image processing. "
    "Users can upload an image, apply filters, introduce different types of noise, perform edge detection, or analyze images in the "
    "frequency domain. The toolkit is divided into multiple modules, each responsible for a specific operation such as filtering, "
    "noise modeling, or Fourier analysis."
)

# Methodology
doc.add_heading("Methodology", level=2)

doc.add_paragraph(
    "The toolkit is structured into different components that perform specialized tasks in image processing. "
    "Each part contributes to understanding how digital images can be manipulated and analyzed using computer vision techniques."
)

# Filtering Section
doc.add_heading("1. Image Filtering", level=3)
doc.add_paragraph(
    "Filtering is the process of modifying an image to achieve certain effects. "
    "This toolkit implements three main convolution filters: Gaussian, Laplacian, and Gabor filters. "
    "The Gaussian filter smooths the image to reduce noise, the Laplacian filter enhances edges, "
    "and the Gabor filter detects textures and specific orientations in images."
)

# Noise and Denoising Section
doc.add_heading("2. Noise Models and Denoising", level=3)
doc.add_paragraph(
    "Noise models simulate common types of distortions found in real images. The toolkit includes Gaussian, salt-and-pepper, "
    "and Poisson noise models. It also provides denoising techniques such as median filtering and Gaussian smoothing to "
    "restore image quality after noise addition."
)

# Edge Detection Section
doc.add_heading("3. Gradient-Based Edge Detection", level=3)
doc.add_paragraph(
    "Edge detection helps identify object boundaries within an image. The toolkit uses gradient-based methods such as Sobel, "
    "Prewitt, and Canny edge detectors. These methods rely on first and second derivatives to highlight areas with significant "
    "intensity changes, which usually correspond to edges or borders of objects."
)

# Anisotropic Diffusion Section
doc.add_heading("4. Anisotropic Diffusion", level=3)
doc.add_paragraph(
    "Anisotropic diffusion is a technique that smooths an image while preserving its edges. It works by reducing noise in flat areas "
    "and preventing blurring near important features. This process is particularly useful for enhancing images before edge detection "
    "or segmentation tasks."
)

# Frequency Domain Section
doc.add_heading("5. Frequency Domain Analysis", level=3)
doc.add_paragraph(
    "Frequency domain analysis uses Fourier transforms to represent an image based on its frequency components. "
    "This view helps in understanding which parts of the image correspond to slow or fast variations in intensity. "
    "By visualizing and filtering the frequency spectrum, users can perform operations like blurring, sharpening, and texture analysis."
)

# Implementation Section
doc.add_heading("Implementation", level=2)
doc.add_paragraph(
    "The application was implemented using Python and several powerful libraries. Streamlit was used to create an easy-to-use "
    "web interface, allowing users to upload images, choose filters, and see the processed results in real time. OpenCV handled most "
    "image operations, while NumPy and SciPy supported numerical processing. The project is modular, meaning each component—such as "
    "filters, noise, and edge detection—is organized in its own Python file."
)

# Results Section
doc.add_heading("Results and Analysis", level=2)
doc.add_paragraph(
    "The toolkit successfully demonstrates how different filters and analysis techniques influence image quality and structure. "
    "Applying Gaussian and median filters effectively removes noise, while edge detection highlights important boundaries. "
    "Anisotropic diffusion maintains the balance between smoothing and edge preservation. The Fourier transform visualization helps "
    "understand how details are distributed in the frequency domain, which is crucial in texture and pattern recognition tasks."
)

# Conclusion Section
doc.add_heading("Conclusion and Future Work", level=2)
doc.add_paragraph(
    "The Image Filtering and Analysis Toolkit provides a hands-on way to explore fundamental concepts in computer vision. "
    "It allows students and researchers to experiment with various filtering and analysis techniques in one environment. "
    "Future improvements may include real-time camera input, more advanced denoising algorithms, and integration of deep learning "
    "models for automated image enhancement and feature extraction."
)

# References Section
doc.add_heading("References", level=2)
doc.add_paragraph(
    "1. Gonzalez, R. C., & Woods, R. E. (2018). Digital Image Processing (4th Edition). Pearson.\n"
    "2. OpenCV Documentation – https://docs.opencv.org/\n"
    "3. Streamlit Documentation – https://docs.streamlit.io/"
)

# Save the document
output_path = "/mnt/data/Image_Filtering_and_Analysis_Toolkit_Report.docx"
doc.save(output_path)

output_path
