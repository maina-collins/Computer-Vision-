import cv2
import numpy as np
from skimage.restoration import denoise_nl_means, estimate_sigma
from scipy.ndimage import median_filter, gaussian_filter

def median_denoise(img, ksize=3):
    return median_filter(img, size=ksize)

def gaussian_denoise(img, sigma=1.0):
    return gaussian_filter(img, sigma=sigma)

def nl_means_denoise(img, h=None, patch_size=7, patch_distance=11, fast_mode=True):
    sigma_est = estimate_sigma(img, channel_axis=None)
    if h is None:
        h = 0.8 * sigma_est
    den = denoise_nl_means(img, h=h, patch_size=patch_size, patch_distance=patch_distance, fast_mode=fast_mode)
    return den

def bilateral_denoise(img, d=9, sigma_color=75, sigma_space=75):
    if img.dtype != np.uint8:
        img_u8 = (img * 255).astype(np.uint8)
    else:
        img_u8 = img
    den = cv2.bilateralFilter(img_u8, d=d, sigmaColor=sigma_color, sigmaSpace=sigma_space)
    return den.astype(np.float32) / 255.0