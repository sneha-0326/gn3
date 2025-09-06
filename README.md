Skill 3 — NumPy Basics: Image Stats

This mini-project demonstrates how to extract basic statistics from an image using NumPy and OpenCV(or Pillow as fallback).  
The script loads an image and prints:  
-Shape → (Height, Width, Channels)  
-Mean pixel value → average brightness/color  
-Standard deviation → variation in pixel values  


Project Structure
gesturnetskill-3/
│── image_stats.py
│── sample/
│ └── test.jpg
│── README.md

Usage
python image_stats.py sample/test.jpg

🖼 Example Output
Image: sample/test.jpg
Shape: (512, 512, 3)
Mean: 123.45
Std Dev: 56.78

Why This Matters
Shape → tells you image dimensions & color channels.
Mean & Std Dev → useful for data preprocessing, e.g. normalizing images before training ML models.