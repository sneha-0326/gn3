import cv2
import numpy as np
import sys

def image_stats(image_path):
    # Step 1: Load the image
    image = cv2.imread(image_path)

    if image is None:
        print(f"❌ Error: Could not open {image_path}")
        return

    # Step 2: Get shape (rows, cols, channels)
    shape = image.shape

    # Step 3: Calculate mean and standard deviation
    mean = np.mean(image)
    std = np.std(image)

    # Step 4: Print results
    print(f"📂 Image: {image_path}")
    print(f"📐 Shape (H, W, C): {shape}")
    print(f"🌗 Mean pixel value: {mean:.2f}")
    print(f"📊 Standard deviation: {std:.2f}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("⚡ Usage: python image_stats.py <image_path>")
    else:
        image_stats(sys.argv[1])
