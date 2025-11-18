from docx import Document
from docx.shared import Inches

# Create combined Word document
doc = Document()

# ----------------------------
# Cover Page
# ----------------------------
doc.add_heading("Image Filtering and Analysis Toolkit & Understanding Image Noise", 0)
doc.add_paragraph(
    "Course: Computer Vision\n"
    "Instructor: Mr. Andrew Yotui\n"
    "Institution: Zetech University\n\n"
    "Group Members:\n"
    " - Collins Maina – BCS-03-0001/2025\n"
    " - Geoffrey Wanene – BCS-03-0006/2025\n\n"
    "Date of Submission: 4th November 2025"
)
doc.add_page_break()

# ----------------------------
# Section 1: Image Filtering and Analysis Toolkit
# ----------------------------
doc.add_heading("1. Image Filtering and Analysis Toolkit", level=1)

doc.add_heading("Abstract", level=2)
doc.add_paragraph(
    "This project focuses on building an Image Filtering and Analysis Toolkit designed to explore various aspects of image processing. "
    "It includes implementations of different filters, noise models, edge detection techniques, and frequency domain analysis tools. "
    "The toolkit helps users visualize the effects of filtering, understand the role of noise, and analyze images in both spatial and frequency domains. "
    "By combining theory with interactive visualization, the project enhances the understanding of fundamental computer vision concepts."
)

doc.add_heading("Objectives", level=2)
doc.add_paragraph(
    "The main objectives of this project are:\n"
    "1. To implement and compare different convolution-based filters such as Gaussian, Laplacian, and Gabor.\n"
    "2. To simulate various noise models and apply denoising methods to restore image quality.\n"
    "3. To perform edge detection using first and second derivative techniques.\n"
    "4. To apply anisotropic diffusion for edge-preserving image smoothing.\n"
    "5. To analyze images in the frequency domain using Fourier transforms and visualize the transformations."
)

doc.add_heading("Introduction", level=2)
doc.add_paragraph(
    "Image filtering and analysis are essential components in computer vision and digital image processing. "
    "They involve modifying and extracting useful information from images using mathematical operations such as convolution and Fourier transforms. "
    "This toolkit provides a hands-on approach to learning about image enhancement, noise reduction, and feature extraction. "
    "It serves as an interactive application for applying, visualizing, and comparing multiple filtering and analysis techniques."
)

doc.add_heading("Methodology", level=2)
doc.add_paragraph(
    "The Image Filtering and Analysis Toolkit integrates several core image processing techniques. "
    "Each part of the toolkit was implemented using Python and the OpenCV library, providing both functionality and visualization capabilities."
)

doc.add_heading("1. Convolution Filters", level=3)
doc.add_paragraph(
    "Convolution filters are used to enhance or detect features in images. "
    "The Gaussian filter smooths images and reduces noise, the Laplacian filter detects edges, "
    "and the Gabor filter captures texture and orientation information. Each filter is adjustable, allowing users to modify parameters such as kernel size and frequency."
)
doc.add_paragraph("Diagram: Example convolution operation with a 3x3 kernel applied to an image.")

doc.add_heading("2. Noise Models and Denoising", level=3)
doc.add_paragraph(
    "To simulate real-world image degradation, noise models like Gaussian, salt-and-pepper, and Poisson noise were implemented. "
    "Various denoising techniques, including median filtering and Gaussian blurring, were then applied to restore image quality. "
    "The comparison between noisy and cleaned images helps visualize the performance of each denoising method."
)
doc.add_paragraph("Diagram: Comparison showing an original image, noisy image, and denoised output.")

doc.add_heading("3. Gradient-Based Edge Detection", level=3)
doc.add_paragraph(
    "Gradient-based edge detection uses first and second-order derivatives to highlight boundaries in images. "
    "Techniques like the Sobel and Laplacian operators were used to detect areas with high intensity variation, revealing object edges and structures."
)
doc.add_paragraph("Diagram: Edge-detected output using Sobel and Laplacian filters.")

doc.add_heading("4. Anisotropic Diffusion", level=3)
doc.add_paragraph(
    "Anisotropic diffusion is a smoothing method that reduces noise while preserving edges. "
    "Unlike simple blurring filters, it applies selective diffusion based on intensity gradients, "
    "ensuring that important image features such as edges remain sharp while flat regions are smoothed."
)
doc.add_paragraph("Diagram: Illustration showing diffusion preserving edges while smoothing flat regions.")

doc.add_heading("5. Frequency Domain Analysis", level=3)
doc.add_paragraph(
    "Frequency domain analysis involves transforming the image using the Fourier Transform. "
    "This process separates the image into its frequency components, allowing for filtering operations like high-pass and low-pass filtering. "
    "The toolkit visualizes both the original image and its frequency spectrum, helping users understand how filters affect frequency content."
)
doc.add_paragraph("Diagram: Visualization of an image and its Fourier Transform (frequency spectrum).")

doc.add_heading("Implementation Overview", level=2)
doc.add_paragraph(
    "The toolkit was implemented using Python and the Streamlit framework to provide an interactive interface. "
    "Users can upload images, apply filters, introduce noise, and visualize results in real time. "
    "Libraries such as NumPy, OpenCV, and Matplotlib handle the image processing, while Streamlit manages the front-end display."
)

doc.add_heading("Results and Analysis", level=2)
doc.add_paragraph(
    "The results demonstrate that each filter and noise model behaves as expected. Gaussian filtering effectively removes high-frequency noise, "
    "while Laplacian and Sobel operators accurately detect edges. Gabor filters show strong responses to textures with specific orientations. "
    "Anisotropic diffusion successfully smooths flat regions while maintaining clear edges, and frequency analysis provides insight into how spatial operations affect the frequency spectrum."
)
doc.add_paragraph("Diagram: Summary comparison of filtering, edge detection, and diffusion outputs.")

doc.add_heading("Conclusion and Future Work", level=2)
doc.add_paragraph(
    "This project successfully developed an Image Filtering and Analysis Toolkit that showcases fundamental image processing techniques. "
    "Through visualization and interaction, users gain a deeper understanding of how different filters and transformations affect images. "
    "In the future, the toolkit can be expanded to include advanced denoising techniques such as bilateral filtering and deep learning-based restoration methods."
)

doc.add_heading("References", level=2)
doc.add_paragraph(
    "[1] Gonzalez, R. C., & Woods, R. E. (2018). Digital Image Processing (4th Edition). Pearson.\n"
    "[2] OpenCV Documentation: https://docs.opencv.org\n"
    "[3] Streamlit Documentation: https://docs.streamlit.io"
)

doc.add_page_break()

# ----------------------------
# Section 2: Understanding Image Noise
# ----------------------------
doc.add_heading("2. Understanding Image Noise in Computer Vision", level=1)

doc.add_heading("Introduction", level=2)
doc.add_paragraph(
    "In image processing, noise refers to unwanted random variations in pixel intensity that degrade image quality. "
    "Noise can obscure important features, distort color information, and make analysis tasks like edge detection or object recognition less accurate."
)

doc.add_heading("Types of Image Noise", level=2)
doc.add_paragraph(
    "There are several types of noise commonly encountered in computer vision. Each type affects the image differently depending on its source and characteristics."
)

# Gaussian Noise
doc.add_heading("1. Gaussian Noise", level=3)
doc.add_paragraph(
    "Gaussian noise adds random variations to pixel values following a normal (bell-curve) distribution. "
    "It appears as fine graininess across the image and is usually caused by sensor or electronic interference."
)
doc.add_paragraph("Diagram: Original image vs. image affected by Gaussian noise.")

# Salt and Pepper Noise
doc.add_heading("2. Salt-and-Pepper Noise", level=3)
doc.add_paragraph(
    "Salt-and-pepper noise appears as random black and white pixels scattered throughout the image. "
    "It often results from faulty sensors, dust, or transmission errors."
)
doc.add_paragraph("Diagram: Example image with black and white noise dots.")

# Poisson Noise
doc.add_heading("3. Poisson (Shot) Noise", level=3)
doc.add_paragraph(
    "Poisson noise, also known as shot noise, depends on the intensity of the signal. "
    "It occurs in low-light conditions where the number of photons captured by a camera sensor fluctuates randomly."
)
doc.add_paragraph("Diagram: Comparison showing low-light image with visible Poisson noise.")

# Speckle Noise
doc.add_heading("4. Speckle Noise", level=3)
doc.add_paragraph(
    "Speckle noise is a multiplicative noise that distorts fine image details. "
    "It is common in radar and medical imaging systems such as ultrasound."
)
doc.add_paragraph("Diagram: Illustration of a medical scan affected by speckle noise.")

doc.add_heading("Effects of Noise", level=2)
doc.add_paragraph(
    "Noise reduces image clarity, decreases contrast, and can obscure details. "
    "It makes subsequent processing tasks like segmentation, feature extraction, or classification more challenging."
)

doc.add_heading("Denoising Techniques", level=2)
doc.add_paragraph(
    "To restore image quality, various denoising algorithms are applied:\n"
    "- **Mean Filter:** Averages neighboring pixels but can blur edges.\n"
    "- **Median Filter:** Replaces each pixel with the median of its neighbors, effective for salt-and-pepper noise.\n"
    "- **Gaussian Filter:** Smooths random variations while maintaining structure.\n"
    "- **Anisotropic Diffusion:** Reduces noise while preserving edges by selectively smoothing low-gradient areas."
)
doc.add_paragraph("Diagram: Side-by-side comparison of noisy and denoised images using different filters.")

doc.add_heading("Conclusion", level=2)
doc.add_paragraph(
    "Image noise is an unavoidable part of digital imaging. Understanding different types of noise and how to handle them is crucial in computer vision. "
    "By applying appropriate denoising techniques, images can be restored to better quality, improving performance in analysis tasks such as object detection and recognition."
)

# Save the combined document
file_path =  r'C:\Users\nganga\Downloads\Image_Toolkit_and_Noise_Report.docx'

doc.save(file_path)

file_path
