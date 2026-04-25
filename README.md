
# Snap-to-Structure

### Image-to-3D Reconstruction Web Application

## 1. Project Overview

**Snap-to-Structure** is a web-based application that converts a **2D image into a 3D structure** using computer vision and deep learning techniques. The system processes an uploaded image, detects structural features, and generates a simplified **3D representation** of the object.

The application is built with a **modern full-stack architecture** combining a **Python FastAPI backend** for AI processing and a **React-based frontend** for interactive visualization.

The goal of the project is to demonstrate how **computer vision pipelines and 3D rendering technologies** can be integrated into a practical web application.

---

# 2. System Architecture

The application follows a **three-layer architecture**.

### 1. Frontend Layer

Responsible for user interaction and visualization.

Technologies used:

* React.js / HTML / CSS
* Three.js for 3D visualization
* JavaScript for UI logic

Functions:

* Upload image
* Send image to backend API
* Display reconstructed 3D model
* Provide interactive controls (rotate, zoom)

---

### 2. Backend Layer

Responsible for processing images and running reconstruction algorithms.

Technologies used:

* Python
* FastAPI
* OpenCV
* NumPy
* PyTorch (if model-based reconstruction is used)

Functions:

* Receive image from frontend
* Preprocess image
* Extract structural features
* Generate 3D point data
* Return structured data for rendering

---

### 3. Processing Layer

Handles the **core computer vision operations**.

Main operations:

1. Image preprocessing
2. Edge detection
3. Feature extraction
4. Depth estimation (approximation)
5. 3D point generation

---

# 3. Project Folder Structure

```
snap_to_structure
│
├── backend
│   ├── main.py
│   ├── reconstruction.py
│   ├── utils.py
│   └── requirements.txt
│
├── frontend
│   ├── src
│   │   ├── components
│   │   │   ├── Upload.js
│   │   │   ├── Viewer.js
│   │   │   └── Navbar.js
│   │   ├── App.js
│   │   └── index.js
│   │
│   └── package.json
│
├── models
│   └── reconstruction_model.py
│
├── static
│
├── README.md
└── .gitignore
```

---

---

# 5. Backend Setup

### Create Virtual Environment

Windows:

```bash
python -m venv venv
```

Activate environment:

```bash
venv\Scripts\activate
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

Typical requirements:

```
fastapi
uvicorn
opencv-python
numpy
pillow
torch
```

---

### Start Backend Server

Run:

```bash
uvicorn backend.main:app --reload
```

Server will run at:

```
http://127.0.0.1:8000
```

API documentation available at:

```
http://127.0.0.1:8000/docs
```

---

# 6. Frontend Setup

Navigate to frontend directory:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Run development server:

```bash
npm start
```

Frontend will run at:

```
http://localhost:3000
```

---

# 7. Application Workflow

The working pipeline of the system follows these steps.

### Step 1: Image Upload

User uploads an image through the web interface.

### Step 2: API Request

Frontend sends the image to the backend API endpoint.

```
POST /reconstruct
```

---

### Step 3: Image Preprocessing

Backend performs preprocessing operations such as:

* resizing
* noise reduction
* grayscale conversion

Example:

```python
image = cv2.imread(path)
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
```

---

### Step 4: Feature Detection

Important structural edges are extracted using algorithms such as:

* Canny Edge Detection
* Contour detection

Example:

```python
edges = cv2.Canny(gray, 100, 200)
```

---

### Step 5: Depth Approximation

Depth values are estimated based on image features and intensity gradients.

Example approach:

* relative depth mapping
* geometric projection

---

### Step 6: 3D Point Generation

Detected edges are converted into **3D coordinate points**.

Example:

```
(x, y) → (x, y, depth)
```

This produces a **point cloud representation**.

---

### Step 7: Rendering

Frontend uses **Three.js** to visualize the generated structure as a **3D model**.

Features available:

* rotate
* zoom
* pan

---

# 8. API Endpoints

## Upload Image

Endpoint:

```
POST /reconstruct
```

Input:

```
multipart/form-data
```

Parameter:

```
file: image
```

Response example:

```json
{
  "points": [
    [0.23, 0.45, 0.12],
    [0.30, 0.40, 0.15]
  ]
}
```

---

# 9. Key Technologies Used

| Technology | Purpose                  |
| ---------- | ------------------------ |
| FastAPI    | Backend API framework    |
| Python     | Core processing          |
| OpenCV     | Image processing         |
| NumPy      | Mathematical computation |
| React.js   | Frontend UI              |
| Three.js   | 3D rendering             |
| Uvicorn    | ASGI server              |

---

# 10. Testing the Application

Steps to test:

1. Start backend server
2. Start frontend server
3. Open browser

```
http://localhost:3000
```

4. Upload an image
5. Wait for reconstruction
6. Interact with generated 3D model

---

# 11. Performance Considerations

To improve performance:

* Use image resizing before processing
* Limit maximum image size
* Use GPU acceleration for deep learning models
* Optimize rendering using buffer geometry in Three.js

---

# 12. Limitations

Current limitations of the system:

* Reconstruction accuracy depends on image quality
* Single image reconstruction provides only approximate depth
* Complex scenes may produce noisy structures

---

# 13. Future Improvements

Possible future enhancements include:

* Multi-view image reconstruction
* Integration with neural depth estimation models
* Real-time 3D reconstruction
* Export models in **OBJ / GLTF formats**
* Cloud deployment with GPU support

---

# 14. Conclusion

Snap-to-Structure demonstrates how **computer vision techniques and web technologies** can be combined to create an interactive system that converts **2D images into 3D structural representations**.

The project highlights the integration of:

* AI-based image processing
* RESTful backend services
* interactive 3D web visualization

This architecture provides a strong foundation for future development of **advanced 3D reconstruction systems and AI-driven visual applications**.

---
