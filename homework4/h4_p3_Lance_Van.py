# Lance Van
# 3A
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import sys
def image_load(filename):
    return plt.imread(filename)


# Part A
def convert_bw(img: np.ndarray) -> np.ndarray:
    avg = np.mean(img, axis=2).astype(np.uint8)
    avg = avg[:, :, np.newaxis]
    bw = avg * np.ones(3, dtype=np.uint8)
    return bw

img = image_load("homework4/florida-keys-800-480.jpg")
bw_img = convert_bw(img)

print("Original shape:", img.shape)
print("Converted shape:", bw_img.shape)
print("Original dtype:", img.dtype)
print("Converted dtype:", bw_img.dtype)

plt.imshow(bw_img)
plt.title("Black and White Image")
plt.show()
# this will show the first static black and white image, you close this to see the animation
 #3B
def image_gen(filename: str, steps: int = 30):
    img1 = image_load(filename)
    img2 = convert_bw(img1)

    svalues = np.hstack([
        np.linspace(0.0, 1.0, steps),
        np.linspace(1.0, 0, steps)
    ])

    images = [np.uint8(img1 * (1.0 - s) + img2 * s)
              for s in svalues]

    while True:
        for img in images:
            yield img

# 3C
fig = plt.figure()

im = plt.imshow(
    image_load("homework4/florida-keys-800-480.jpg"),
    interpolation="none",
    animated=True
)

imggen = image_gen("homework4/florida-keys-800-480.jpg", steps=30)

def updatefig(*args):
    global imggen
    img_array = next(imggen)
    im.set_array(img_array)
    return (im,)

ani = animation.FuncAnimation(
    fig, updatefig, interval=60, blit=False,
    cache_frame_data=False
)

plt.title("Color to Black and White")
plt.show()