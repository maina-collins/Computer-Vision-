import cv2
import numpy as np
from scipy import ndimage

def sobel_edges(img):
    dx = cv2.Sobel(img, cv2.CV_64F, 1, 0, ksize=3)
    dy = cv2.Sobel(img, cv2.CV_64F, 0, 1, ksize=3)
    mag = np.hypot(dx, dy)
    angle = np.arctan2(dy, dx)
    return mag, angle

def prewitt_edges(img):
    kx = np.array([[1,0,-1],[1,0,-1],[1,0,-1]])
    ky = kx.T
    dx = ndimage.convolve(img.astype(float), kx)
    dy = ndimage.convolve(img.astype(float), ky)
    mag = np.hypot(dx, dy)
    angle = np.arctan2(dy, dx)
    return mag, angle

def laplacian_of_gaussian(img, sigma=1.0):
    g = ndimage.gaussian_filter(img, sigma=sigma)
    lap = ndimage.laplace(g)
    return lap