import streamlit as st
import numpy as np
import cv2
from skimage import img_as_float
from img_toolkit import filters, noise, denoise, edges, diffusion, freq, metrics

st.set_page_config(layout='wide', page_title='Image Filtering & Analysis Toolkit')

st.title("Group 4 — Image Filtering & Analysis Toolkit (Simple UI)")
st.write("Collins Maina, Geoffrey Wanene — interactive demo")

st.sidebar.header("Controls")
uploaded = st.sidebar.file_uploader("Upload grayscale image (png/jpg)", type=['png','jpg','jpeg'])
if uploaded is None:
    from skimage import data
    img = img_as_float(data.camera())
    st.sidebar.write("Using built-in sample image (camera).")
else:
    file_bytes = np.asarray(bytearray(uploaded.read()), dtype=np.uint8)
    bgr = cv2.imdecode(file_bytes, cv2.IMREAD_UNCHANGED)
    if bgr is None:
        st.error("Can't read image")
        st.stop()
    if bgr.ndim == 3:
        img = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)/255.0
    else:
        img = bgr.astype(np.float32)/255.0

st.sidebar.markdown("### Noise")
noise_type = st.sidebar.selectbox("Noise type", ['None','Gaussian','Salt & Pepper','Poisson'])
if noise_type == 'Gaussian':
    g_mean = st.sidebar.number_input("Gaussian mean", value=0.0, format="%.3f")
    g_sigma = st.sidebar.slider("Gaussian sigma", 0.0, 0.5, value=0.05)
elif noise_type == 'Salt & Pepper':
    sp_amount = st.sidebar.slider("Amount", 0.0, 0.5, value=0.05)
    sp_ratio = st.sidebar.slider("Salt vs pepper", 0.0, 1.0, value=0.5)

st.sidebar.markdown("### Convolution Filters")
filt = st.sidebar.selectbox("Filter", ['None','Gaussian','Laplacian','Gabor'])
if filt == 'Gaussian':
    f_sigma = st.sidebar.slider("Sigma", 0.1, 10.0, 1.0)
elif filt == 'Gabor':
    f_theta = st.sidebar.slider("Theta (deg)", 0, 180, 0)
    f_freq = st.sidebar.slider("Frequency (cycles/pixel)", 0.01, 0.5, 0.2)

st.sidebar.markdown("### Denoising")
den = st.sidebar.selectbox("Denoise method", ['None','Median','Gaussian','Bilateral','NL Means'])

st.sidebar.markdown("### Smoothing")
use_diffusion = st.sidebar.checkbox("Apply anisotropic diffusion", value=False)
if use_diffusion:
    niter = st.sidebar.slider("Iterations", 1, 50, 10)
    kappa = st.sidebar.slider("Kappa", 1.0, 100.0, 20.0)

st.sidebar.markdown("### Frequency")
show_fft = st.sidebar.checkbox("Show FFT magnitude", value=False)
bandpass = st.sidebar.checkbox("Apply bandpass", value=False)
if bandpass:
    low_r = st.sidebar.slider("Low radius", 0, 100, 10)
    high_r = st.sidebar.slider("High radius", 1, 200, 50)

img0 = img.copy()
if noise_type == 'Gaussian':
    img_noisy = noise.add_gaussian_noise(img0, mean=g_mean, sigma=g_sigma)
elif noise_type == 'Salt & Pepper':
    img_noisy = noise.add_salt_pepper(img0, amount=sp_amount, salt_vs_pepper=sp_ratio)
elif noise_type == 'Poisson':
    img_noisy = noise.add_poisson_noise(img0)
else:
    img_noisy = img0

if filt == 'Gaussian':
    img_f = filters.gaussian_filter(img_noisy, sigma=f_sigma)
elif filt == 'Laplacian':
    lap = filters.laplacian_filter((img_noisy*255).astype('uint8'), ksize=3)
    img_f = np.clip((lap - lap.min())/(lap.max()-lap.min()+1e-12), 0, 1)
elif filt == 'Gabor':
    theta_rad = np.deg2rad(f_theta)
    gabor_out, kernel = filters.gabor_filter(img_noisy, frequency=f_freq, theta=theta_rad)
    img_f = (gabor_out - gabor_out.min())/(gabor_out.max()-gabor_out.min()+1e-12)
else:
    img_f = img_noisy

if den == 'Median':
    img_dn = denoise.median_denoise(img_f, ksize=3)
elif den == 'Gaussian':
    img_dn = denoise.gaussian_denoise(img_f, sigma=1.0)
elif den == 'Bilateral':
    img_dn = denoise.bilateral_denoise(img_f, d=9)
elif den == 'NL Means':
    img_dn = denoise.nl_means_denoise(img_f)
else:
    img_dn = img_f

if use_diffusion:
    img_out = diffusion.anisotropic_diffusion(img_dn, num_iter=niter, kappa=kappa, gamma=0.15, option=1)
else:
    img_out = img_dn

psnr_noisy = metrics.compute_psnr(img0, img_noisy)
psnr_out = metrics.compute_psnr(img0, img_out)
ssim_noisy = metrics.compute_ssim(img0, img_noisy)
ssim_out = metrics.compute_ssim(img0, img_out)

col1, col2, col3 = st.columns([1,1,1])
with col1:
    st.image(img0, caption='Original', use_column_width=True)
with col2:
    st.image(img_noisy, caption=f'Noisy (PSNR {psnr_noisy:.2f}, SSIM {ssim_noisy:.3f})', use_column_width=True)
with col3:
    st.image(img_out, caption=f'Processed (PSNR {psnr_out:.2f}, SSIM {ssim_out:.3f})', use_column_width=True)

st.markdown("## Edge detection")
edge_method = st.selectbox("Edge method", ['Sobel','Prewitt','LoG'])
if edge_method == 'Sobel':
    mag, angle = edges.sobel_edges(img_out)
elif edge_method == 'Prewitt':
    mag, angle = edges.prewitt_edges(img_out)
else:
    mag = edges.laplacian_of_gaussian(img_out, sigma=1.0)
st.image(np.clip(mag/ (mag.max()+1e-12), 0,1), caption='Edge magnitude', use_column_width=True)

st.markdown("### Frequency bandpass (optional)")
if bandpass:
    img_bp = freq.bandpass_filter_fft(img0, low_radius=low_r, high_radius=high_r)
    st.image((img_bp - img_bp.min())/(img_bp.max()-img_bp.min()+1e-12), caption='Bandpass result', use_column_width=True)