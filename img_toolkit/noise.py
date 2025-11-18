import numpy as np

def add_gaussian_noise(img, mean=0.0, sigma=0.05):
    noisy = img + np.random.normal(mean, sigma, img.shape)
    return np.clip(noisy, 0.0, 1.0)

def add_salt_pepper(img, amount=0.05, salt_vs_pepper=0.5):
    out = np.copy(img)
    num_pixels = img.size
    num_salt = np.ceil(amount * num_pixels * salt_vs_pepper).astype(int)
    num_pepper = np.ceil(amount * num_pixels * (1.0 - salt_vs_pepper)).astype(int)
    coords = [np.random.randint(0, i, num_salt) for i in img.shape]
    out[tuple(coords)] = 1.0
    coords = [np.random.randint(0, i, num_pepper) for i in img.shape]
    out[tuple(coords)] = 0.0
    return out

def add_poisson_noise(img):
    img_scaled = img * 255.0
    noisy = np.random.poisson(img_scaled).astype(np.float32) / 255.0
    return np.clip(noisy, 0.0, 1.0)