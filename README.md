# Snap to Structure

Snap to Structure is an AI-driven system that reconstructs a **3D representation from a single 2D image**.
The project combines **deep learning depth estimation** with **3D visualization techniques** to demonstrate a full pipeline from image input to interactive 3D reconstruction.

The application processes an uploaded image, estimates its depth using a neural network, generates a point cloud and mesh representation, and renders the final 3D model in an interactive viewer.

---

# Features

* Image to 3D reconstruction pipeline
* Depth estimation using the **MiDaS neural network**
* Point cloud generation from depth maps
* Mesh generation using triangulation
* Interactive visualization with **Three.js**
* Rotating 3D reconstruction viewer
* Step-by-step pipeline visualization

---

# Reconstruction Pipeline

The system processes an image through the following stages:

1. **Input Image** – User uploads an image.
2. **Depth Map** – Depth is estimated using the MiDaS model.
3. **Point Cloud** – Depth values are converted into 3D points.
4. **Mesh Generation** – A triangular mesh surface is generated from the point cloud.
5. **Final Reconstruction** – The combined model is visualized interactively.

---

# Technology Stack

## Backend

* Python
* FastAPI
* PyTorch
* MiDaS Depth Estimation
* OpenCV
* NumPy
* SciPy

## Frontend

* HTML
* CSS
* JavaScript
* Three.js

---

# Project Structure

snap_to_structure

backend
 main.py
 inference.py
 config.py

processing
 pointcloud_generator.py
 mesh_generator.py

frontend
 index.html
 js

uploads
output

README.md

---

# Installation

Clone the repository

git clone https://github.com/YOUR_USERNAME/snap-to-structure.git

Navigate to the project directory

cd snap-to-structure

Create a virtual environment

python -m venv venv

Activate the virtual environment

Windows
venv\Scripts\activate

Install dependencies

pip install fastapi uvicorn numpy opencv-python pillow torch torchvision scipy python-multipart

---

# Running the Application

Start the FastAPI server

uvicorn backend.main:app --reload

Open the application in a browser

http://127.0.0.1:8000

---

# How It Works

The system uses a deep learning model to estimate the relative depth of each pixel in the input image.
This depth information is transformed into a 3D point cloud and then into a mesh representation.
The frontend renders the result using Three.js to allow interactive visualization of the reconstructed structure.

---

# Future Improvements

* Texture mapping for realistic models
* Export reconstructed models as OBJ or GLB
* Improved mesh generation methods
* GPU acceleration for faster processing
* Multi-view reconstruction support

---

# Author

Asish Samiraju

---

# License

This project is released under the MIT License.
