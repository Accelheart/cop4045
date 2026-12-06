import numpy as np
import matplotlib.pyplot as plt
from image_blur import image_load, image_save, img_blur
# Lance Van

# 4A
def img_miniature(img: np.ndarray,
                  top_blur: int = 31,
                  bottom_blur: int = 15) -> np.ndarray:

    h, w, channels = img.shape
    first_boundary = h // 3
    second_boundary = (2 * h) // 3
    top_weights = np.ones((top_blur, top_blur))
    bottom_weights = np.ones((bottom_blur, bottom_blur))
    top_img = img_blur(img, top_weights)
    bottom_img = img_blur(img, bottom_weights)
    result = img.copy()
    result[:first_boundary] = top_img[:first_boundary]
    result[second_boundary:] = bottom_img[second_boundary:]

    return result

# 4B
def main():
    img = image_load("homework4/Freedom.png")
    # takes a while to load because its a png and i scale the pixel values and convert the integers 
    if img.dtype != np.uint8:
        img = (img * 255).astype(np.uint8)

    img = img[:, :, :3]

    miniature = img_miniature(img, 31, 15)

    image_save("homework4/miniature.png", miniature)

    fig, axes = plt.subplots(1, 2, figsize=(14, 6))

    axes[0].imshow(img)
    axes[0].set_title("Original Image")
    axes[0].axis("off")

    axes[1].imshow(miniature)
    axes[1].set_title("Miniature Effect")
    axes[1].axis("off")

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()