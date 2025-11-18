import numpy as np

def anisotropic_diffusion(img, num_iter=10, kappa=20, gamma=0.1, option=1):
    img = img.astype(np.float32)
    diff = img.copy()
    for i in range(num_iter):
        north = np.roll(diff, -1, axis=0) - diff
        south = np.roll(diff, 1, axis=0) - diff
        east  = np.roll(diff, -1, axis=1) - diff
        west  = np.roll(diff, 1, axis=1) - diff

        if option == 1:
            cN = np.exp(-(north/kappa)**2)
            cS = np.exp(-(south/kappa)**2)
            cE = np.exp(-(east /kappa)**2)
            cW = np.exp(-(west /kappa)**2)
        else:
            cN = 1.0 / (1.0 + (north/kappa)**2)
            cS = 1.0 / (1.0 + (south/kappa)**2)
            cE = 1.0 / (1.0 + (east /kappa)**2)
            cW = 1.0 / (1.0 + (west /kappa)**2)

        diff += gamma * (cN * north + cS * south + cE * east + cW * west)
    return diff