# 🛣️ Pothole Measurement using OpenCV

A simple Computer Vision project that allows users to measure pothole dimensions from an image using Python and OpenCV.  
The system enables manual selection of the pothole region and calculates its width and height in both pixels and centimeters.

This project is part of a Road Monitoring System concept and demonstrates how computer vision can assist in analyzing road damage.



---

## 📌 Features

- Manual pothole region selection using bounding box
- Calculates pothole width and height
- Converts pixel measurements into centimeters
- Displays the selected pothole region visually
- Lightweight and easy to use implementation

---

## 🛠️ Tech Stack

- Python
- OpenCV
- Computer Vision
- NumPy

---

## 📂 Project Structure

```
pothole-measurement/
│
├── main.py
├── pothole.png
└── README.md
```

---

## ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/pothole-measurement.git
cd pothole-measurement
```

Install required dependencies

```bash
pip install opencv-python
```

---

## ▶️ How It Works

1. The program loads an image containing a pothole.
2. The user manually selects the pothole area using a bounding box.
3. OpenCV calculates the width and height of the selected region in pixels.
4. The system converts pixel measurements into centimeters using a conversion factor.

---

## 🚀 Usage

Run the script

```bash
python main.py
```

Steps:

1. A window will open displaying the image.
2. Drag the mouse to select the pothole area.
3. Press **ENTER** or **SPACE** to confirm the selection.
4. The pothole dimensions will be displayed in the terminal.

Example output:

```
Pothole Width: 303 pixels (151.5 cm)
Pothole Height: 118 pixels (59.0 cm)
```

---

## 🖼️ Example

You can add a screenshot of the pothole detection and measurement result here.

---

## ⚠️ Note

The accuracy of the measurement depends on the pixel-to-centimeter conversion factor used in the code.

```python
PIXEL_TO_CM = 0.5
```

For better accuracy, calibration should be done using an object of known size in the image.

---

## 🔮 Future Improvements

- Automatic pothole detection using Deep Learning
- Area and depth estimation
- Real-time pothole detection using video input
- Integration with smart road monitoring systems

---

## 🤝 Contributing

Contributions and suggestions are welcome. Feel free to fork this repository and submit a pull request.

