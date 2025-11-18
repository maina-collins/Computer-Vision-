import numpy as np
import cv2
from scipy import ndimage

def gaussian_filter(img, sigma=1.0, ksize=None):
    if ksize is None:
        k = int(6*sigma + 1)
        if k % 2 == 0:
            k += 1
        ksize = (k, k)
    return cv2.GaussianBlur(img, ksize, sigmaX=sigma, sigmaY=sigma)

def laplacian_filter(img, ksize=3, scale=1, delta=0):
    lap = cv2.Laplacian(img, ddepth=cv2.CV_64F, ksize=ksize, scale=scale, delta=delta)
    return lap

def gabor_filter(img, frequency=0.2, theta=0, sigma_x=4.0, sigma_y=4.0, offset=0):
    nstds = 3
    xmax = max(abs(nstds * sigma_x * np.cos(theta)), abs(nstds * sigma_y * np.sin(theta)))
    ymax = max(abs(nstds * sigma_x * np.sin(theta)), abs(nstds * sigma_y * np.cos(theta)))
    xsize = int(np.ceil(max(1, xmax)))
    ysize = int(np.ceil(max(1, ymax)))
    wavelength = 1.0 / max(frequency, 1e-6)
    ksize = (int(2*xsize+1), int(2*ysize+1))
    kernel = cv2.getGaborKernel(ksize, sigma_x, theta, wavelength, 1.0, offset, ktype=cv2.CV_64F)
    filtered = ndimage.convolve(img.astype(float), kernel, mode='reflect')
    return filtered, kernel