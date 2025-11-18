import numpy as np

def compute_fft(img):
    f = np.fft.fft2(img)
    fshift = np.fft.fftshift(f)
    magnitude = np.log1p(np.abs(fshift))
    phase = np.angle(fshift)
    return magnitude, phase

def bandpass_filter_fft(img, low_radius, high_radius):
    rows, cols = img.shape
    crow, ccol = rows//2, cols//2
    Y, X = np.ogrid[:rows, :cols]
    R = np.sqrt((X-ccol)**2 + (Y-crow)**2)
    mask = (R >= low_radius) & (R <= high_radius)
    F = np.fft.fftshift(np.fft.fft2(img))
    F_filtered = F * mask
    img_back = np.fft.ifft2(np.fft.ifftshift(F_filtered))
    img_back = np.real(img_back)
    return img_back