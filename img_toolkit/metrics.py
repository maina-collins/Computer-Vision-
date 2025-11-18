import numpy as np
from skimage.metrics import peak_signal_noise_ratio, structural_similarity

def compute_psnr(img_true, img_test):
    return peak_signal_noise_ratio(img_true, img_test, data_range=1.0)

def compute_ssim(img_true, img_test):
    ssim, _ = structural_similarity(img_true, img_test, full=True, data_range=1.0)
    return ssim