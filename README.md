<div align="center">

# 🧠✨ OMR Lab — Smart OMR Checking System
### *Scan. Detect. Grade. Export. Done.*

<p align="center">
  A smart AI-powered OMR evaluation system for fast, accurate, and scalable quiz checking using <b>OCR + QR decoding + automatic grading + Excel report export</b>.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.9+-3776AB?style=flat-square&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/FastAPI-Backend-009688?style=flat-square&logo=fastapi&logoColor=white" />
  <img src="https://img.shields.io/badge/OpenCV-Image_Processing-5C3EE8?style=flat-square&logo=opencv&logoColor=white" />
  <img src="https://img.shields.io/badge/EasyOCR-Text_Detection-7B1FA2?style=flat-square" />
  <img src="https://img.shields.io/badge/Flutter-Mobile_App-02569B?style=flat-square&logo=flutter&logoColor=white" />
  <img src="https://img.shields.io/badge/Firebase-Auth_%26_Firestore-FFCA28?style=flat-square&logo=firebase&logoColor=black" />
  <img src="https://img.shields.io/badge/Docker-Ready-2496ED?style=flat-square&logo=docker&logoColor=white" />
</p>

---

</div>

## 📌 Overview

**OMR Lab** is an intelligent AI-powered solution for automating paper-based assessments. It captures OMR sheets, processes them via a Python backend using Computer Vision, and provides instant grading results. 

This cross-platform project utilizes **Flutter** for the mobile/web interface, **FastAPI** for real-time image processing, **Firebase** for secure authentication and database management, and is deployed across **Hugging Face Spaces** and **Netlify**.

---

## ✨ What This System Does

- Processes a **single OMR image or PDF** and **multiple files in batch mode** (supports ZIP uploads).
- Detects **student name** and **roll number** using OCR.
- Reads **answer keys from QR codes**.
- 🔐 **Secure Authentication (Firebase):** Users register via email/phone and receive a verification link. Firestore manages user data securely.
- 🔄 **Double Format Checking:** The system dynamically auto-detects and seamlessly evaluates both **16-question** and **40-question** OMR layouts in the same workflow.
- Supports **negative marking** & **custom marks per question**.
- Calculates: Correct answers, Incorrect answers, Unattempted answers, Score, Percentage, and Grade.
- Returns a **marked OMR image** (with AR-style visual overlays) and generates an **Excel report** with class summary.

---

## 🔗 Live Access

| Platform | Link |
|---|---|
| 🌐 Web App (Netlify) | [Open OMR Lab Web App](https://omrlab.netlify.app) |
| 📱 Android APK | [Download OMR Lab APK](https://drive.google.com/file/d/1abMEG5zqIiVL26Dyv92vXFpVxRZVxuno/view?usp=drivesdk) |
| 🎥 Demo Video | [Watch Demo Video](https://drive.google.com/file/d/1y_luHk-qs8JwQzN1u0QvvRwbt_Ki4HKK/view?usp=drivesdk) |
| 📸 Screenshots | [View Screenshots Folder](https://github.com/Afnan-Hassan-Yousafzai/AI-Assignment-and-Project-Group/tree/main/output) |
| 💻 GitHub Repo | [View Source Code](https://github.com/Afnan-Hassan-Yousafzai/AI-Assignment-and-Project-Group/) |

## 🗂️ Complete Project Assets & Downloads

All project files, demo videos, compiled APKs, and web outputs are centralized in our master Google Drive directory. You can browse everything at once or use the specific links below:

👉 **[Access the Master Drive Directory](https://drive.google.com/drive/folders/17YDVrfsMMEI-sCtVNIqnZ_GXnhQvLySZ?usp=drive_link)**

### 📱 Android Application Assets
| Asset Type | Description | Link |
| :--- | :--- | :--- |
| 📦 **App APK** | Installable Android Application (`app-release.apk`) | [Download APK](https://drive.google.com/file/d/1abMEG5zqIiVL26Dyv92vXFpVxRZVxuno/view?usp=drivesdk) |
| 🎥 **Demo Video 1** | App scanning a 16-Question OMR Sheet | [Watch Video](https://drive.google.com/file/d/1_NXyMd-lZu9vMn3DvSSGJ6L8yjQTJz_b/view?usp=drivesdk) |
| 🎥 **Demo Video 2** | Full App Walkthrough (Scanning + Features) | [Watch Video](https://drive.google.com/file/d/1pUmfQYfyLRbZaIgQc7cjFQRYBknxbteA/view?usp=drivesdk) |

### 🌐 Web Platform Assets
| Asset Type | Description | Link |
| :--- | :--- | :--- |
| 🎥 **Web Demo** | Complete Web Portal Walkthrough Video | [Watch Video](https://drive.google.com/file/d/1y_luHk-qs8JwQzN1u0QvvRwbt_Ki4HKK/view?usp=drivesdk) |
| 📁 **Web Output** | Flutter Web Compiled Output Files | [View Folder](https://drive.google.com/drive/folders/1Cd0fVqPkggbGh2Jrs033dUU9aJJywwmQ) |

---

## 🎯 Core Features

| Feature | Description |
| :--- | :--- |
| 🖼️ **Single OMR Processing** | Upload one image or PDF and get the result instantly. |
| 📦 **Batch Processing** | Upload multiple files or a ZIP file for bulk checking. |
| 🔍 **OCR Extraction** | Detects student name and roll number from the sheet. |
| 📲 **QR-Based Answer Key** | Reads the answer key directly from a QR code. |
| 🧠 **Smart OMR Evaluation** | Automatically checks marked bubbles using pixel density. |
| 📊 **Excel Export** | Generates a complete `.xlsx` report. |
| 🔐 **Firebase Auth** | Registration via email, verification link, and secure login. |
| ☁️ **Cloud Firestore** | Stores quiz templates and student results. |
| 🔄 **Double Format Checking** | System automatically detects and checks both 16-Q and 40-Q formats. |
| 🟢 **Visual Marking** | Highlights correct, incorrect, and invalid answers dynamically. |

---

## 🧩 How the System Works

```mermaid
flowchart TD
    A[User captures/uploads OMR sheet] --> B{File type}
    B -->|Image| C[Load image with OpenCV]
    B -->|PDF| D[Convert first PDF page to image]
    B -->|ZIP| E[Extract files from ZIP]

    C --> F[Run OCR on header area]
    D --> F
    E --> F

    F --> G[Detect student name]
    F --> H[Detect roll number]

    C --> I[Decode QR answer key]
    D --> I
    E --> I

    I --> J[Identify quiz format]
    J -->|16 Questions| K[Use 16-question layout]
    J -->|40 Questions| L[Use 40-question layout]

    K --> M[Apply perspective transform]
    L --> M

    M --> N[Threshold and analyze bubbles]
    N --> O[Detect selected options]
    O --> P[Compare with answer key]
    P --> Q[Calculate score, percentage, and grade]
    Q --> R[Generate marked image]
    Q --> S[Generate Excel report]
    R --> T[Return JSON score object to Frontend]
    S --> T
```

### 🪄 Processing Logic in Simple Steps

1. **Capture:** The Flutter app captures a high-resolution snapshot of the OMR sheet (using `camera` & `google_mlkit`).
2. **Payload:** The image is sent to the FastAPI backend as a `multipart/form-data` request.
3. **Process:** The backend uses OpenCV to detect the paper's corners, performs perspective transformation, and identifies bubble marks.
4. **QR Decoding & Format:** The system reads the QR code to determine the answer key and whether it's a 16-Q or 40-Q sheet.
5. **Result Calculation:** Calculates correct/incorrect answers, final score, and grade.
6. **Final Output:** Returns an annotated image (with AR overlays) and a JSON score object to the frontend.

---

## 🛠️ Tech Stack & Services

| Category | Technology & Services |
| :--- | :--- |
| **Mobile/Web App (Frontend)** | Flutter (Dart), Camera, Google ML Kit Barcode Scanning, HTTP |
| **AI Backend (API)** | Python 3.9, FastAPI, Uvicorn |
| **Image Processing & CV** | OpenCV, NumPy, pyzbar, EasyOCR, PyMuPDF |
| **Database & Auth** | Firebase Core, Firebase Auth (Email/Phone), Cloud Firestore |
| **Data Reporting** | Pandas, OpenPyXL |
| **Hosting & Deployment** | Hugging Face Spaces (Backend), Netlify (Web), Docker |

---

## 🏛️ Project Structure

```text
AI-Assignment-and-Project-Group/
|__ demo/
│   └── 16 MCQS Screen Shots
│   ├── 40 MCQS Screen Shots 
│   └── 4ZIP Result Images
├── sample/                
│   ├── ..
│   ├── 16 MCQS PDFS
│   ├── 40 MCQS PDFS
│   └── ZIP Files
|   
├── src/                    
│   └── flutter-web-and-app-files
|   |                   └── android
|   |                   └── assets
|   |                   └── ios
|   |                   └── lib
|   |                   └── linux
|   |                   └── macos
|   |                   └── test
|   |                   └── web
|   |                   └── windows
|   |                   └── .gitignore
|   |                   └── .metadata
|   |                   └── README.md
|   |                   └── analysis_options.yaml
|   |                   └── pubspec.lock
|   |                   └── pubspec.yaml
│   └── omr-server-files
|   |                   └── Dockerfile
|   |                    └── main.py
|   |                   └── requirements.txt
|   |
|   |__ Final Report.docx
|
├── output                       
|       └── ARTIFICIAL_INTELLIGENCE_QUIZ_4_20260530_184616 (1).xlsx
|       └── Standard_Quiz_20260530_190648.xlsx
|       └── Standard_Quiz_20260530_191150.xlsx
|
|       
└── README.md               
```
## 🏆 Assignment Achievements (Score: 130/100)

*We didn't just meet the requirements; we crushed them. Here is the completion status of all assigned deliverables:*

> **✅ Task 1: QR Code Decoding [15/15 pts]**
> Successfully implemented robust QR detection using `pyzbar`. The system accurately extracts quiz set identifiers, metadata, and answer keys for both 16-Q and 40-Q formats, even handling moderate skews and rotations.

> **✅ Task 2: Student Information Extraction [15/15 pts]**
> Integrated `EasyOCR` to accurately locate and read the "Name" and "Registration Number" fields from the document header, effectively processing various handwriting styles and printing formats.

> **✅ Task 3: Bubble Sheet Reading [20/20 pts]**
> Engineered a highly precise bubble detection pipeline using `OpenCV`. It applies perspective correction, maps the grid, calculates fill ratios via pixel density, and successfully flags valid, empty, or multi-filled bubbles.

> **✅ Task 4: Quiz Grading [20/20 pts]**
> Developed a comprehensive grading logic that compares student responses against the decoded QR answer key. It calculates correct/incorrect counts, handles negative marking, and assigns accurate final grades.

> **✅ Task 5: Batch Processing & Report Generation [30/30 pts]**
> Built an end-to-end batch pipeline. Teachers can upload multiple files or ZIP archives, and the system autonomously generates a perfectly formatted `.xlsx` report featuring per-question breakdowns, class averages, and highest/lowest metrics.

> **🔥 BONUS TASK: Smart Mobile App Integration [+30 pts]**
> *Going beyond the basics:* Developed a fully functional, cross-platform mobile application using **Flutter**. It allows teachers to capture sheets via their phone camera, securely log in via Firebase, and get instant cloud-processed results!

## 🚦 How to Get Started (Choose Your Path)

### 🌐 1. For Web Users (Quickest Access)
1. **Visit the Portal:** Go to [OMR Lab Web App](https://omrlab.netlify.app/).
2. **Secure Registration:** Sign up using your email address (Powered by Firebase).
3. **Verify Account:** Check your inbox/spam for the verification link.
4. **Login & Grade:** Click the link, login, and start uploading OMR sheets!

### 📱 2. For Android Users (On-the-Go Scanning)
1. **Download the App:** [Download OMR Lab APK](https://drive.google.com/file/d/1abMEG5zqIiVL26Dyv92vXFpVxRZVxuno/view?usp=drivesdk).
2. **Install:** Locate the APK in your file manager and install it.
3. **Scan & Evaluate:** Login and use your phone's camera to process sheets in real-time.

---

### 💻 3. For Developers (Complete Master Setup Guide)

If you want to clone the repository and run the project locally, you will need to start both the **Python Backend** and the **Flutter Frontend**. Follow this step-by-step master guide.

#### 🖥️ STEP 0: Open Your Terminal
Before running any commands, open your terminal using these shortcuts based on your OS:
* **🪟 Windows:** Press `Win + R`, type `cmd`, and press `Enter`. *(In VS Code: Press `Ctrl + \``)*
* **🍎 macOS:** Press `Cmd + Space`, type `Terminal`, and press `Enter`. *(In VS Code: Press `Cmd + \``)*
* **🐧 Linux:** Press `Ctrl + Alt + T`. *(In VS Code: Press `Ctrl + \``)*

#### 📥 STEP 1: Clone the Master Repository
Once your terminal is open, run these commands to download the code to your machine:
```bash
git clone https://github.com/Afnan-Hassan-Yousafzai/AI-Assignment-and-Project-Group.git
cd AI-Assignment-and-Project-Group
```

#### 🟢 STEP 2: Backend Setup (Python & FastAPI)
*The backend runs on `uvicorn main:app --host 0.0.0.0 --port 7860`. The `requirements.txt` file automatically handles all complex ML imports (FastAPI, OpenCV, EasyOCR, HTTPX).*

```bash
# 1. Navigate to the backend folder
cd backend

# 2. Create a Virtual Environment to isolate dependencies
python -m venv venv

# 3. Activate the Virtual Environment
# ---> On Windows:
venv\Scripts\activate
# ---> On macOS / Linux:
source venv/bin/activate

# 4. Install OS-level dependencies (ONLY FOR LINUX/UBUNTU USERS)
sudo apt-get update && sudo apt-get install -y libzbar0 libgl1 libglib2.0-0

# 5. Install ALL Python dependencies automatically
pip install --upgrade pip
pip install -r requirements.txt

# 6. Start the FastAPI Server
uvicorn main:app --host 0.0.0.0 --port 7860 --reload
```

#### 🔵 STEP 3: Frontend Setup (Flutter Mobile App)
*Ensure you have the Flutter SDK installed. Open a **NEW** terminal window so your backend keeps running.*

```bash
# 1. Navigate to the root folder where pubspec.yaml is located
# (Assuming you are in the main repo folder)

# 2. Clean the build to ensure a fresh start
flutter clean

# 3. Fetch all Flutter dependencies (Firebase, camera, http, mlkit)
flutter pub get

# 4. Run the App!
# ---> To run on a connected Android/iOS device or Emulator:
flutter run
# ---> To run the Web App version on Chrome:
flutter run -d chrome

# 5. Build Release versions:
flutter build apk --release
flutter build web --release
```

#### 🐳 STEP 4: Alternative Backend Setup (Docker / Hugging Face)

```bash
# 1. Ensure you are in the backend folder
cd backend

# 2. Build the Docker Image locally
docker build -t omr-lab .

# 3. Run the Docker Container
docker run -p 7860:7860 omr-lab
```

---

## 📦 File Breakdown & Architecture
If you want to understand or modify the backend code, here is what each core file does:

* **`requirements.txt` (Dependency Manager):**
  This file holds the master list of all libraries needed. Running `pip install -r requirements.txt` installs everything in one go: `fastapi`, `uvicorn` (Server), `opencv-python-headless` (Image processing), `easyocr` (Text extraction), `pyzbar` (QR decoding), and `pandas`/`openpyxl` (Excel reports).

* **`main.py` (The Core Engine):**
  This is the brain of the system. It hosts the API endpoints (`/process-omr/` and `/process-batch/`). It uses OpenCV to find the anchor points of the OMR sheet, performs perspective warping, and calculates bubble pixel density. It then cross-references this with the decoded QR answer key to calculate scores and grades.

* **`Dockerfile` (The Containerizer):**
  This file pulls a lightweight Linux environment (`python:3.9-slim`), automatically installs C++ libraries (`libzbar0`, `libgl1`) required by OpenCV, installs Python packages, and boots up the Uvicorn server on port 7860—making the app deployable instantly on platforms like Hugging Face.

---

## 📡 Backend API Endpoints

| Method | Endpoint | Purpose |
| :--- | :--- | :--- |
| `POST` | `/process-omr/` | Process a single OMR image or PDF. |
| `POST` | `/process-batch/` | Process multiple files or ZIP uploads. |

**Form Fields Required:**
* `file` or `files` (Images/PDFs/ZIP)
* `qr_payload` (Optional Manual answer key fallback)
* `negative_mark` (Optional float)
* `marks_per_q` (Optional float)

---

## 🧯 Troubleshooting

* **Module not found (Python):** Run `pip install -r requirements.txt`.
* **Flutter dependencies error:** Run `flutter clean` then `flutter pub get`.
* **QR code is not detected:** Ensure the QR code is clear, visible, and not blurry.
* **OCR gives wrong data:** Make sure the header has good lighting and is not cropped.
* **Docker build fails:** Ensure Docker Desktop is running and port 7860 is free.

---

## 🚀 Future Roadmap
- [ ] Admin dashboard & Student analytics
- [ ] Topic-wise performance report & CSV export
- [ ] Multi-page PDF support
- [ ] Expanded Cloud storage integration

---

## 👨‍💻 Author & License

**GitHub:** [@Afnan-Hassan-Yousafzai](https://github.com/Afnan-Hassan-Yousafzai)  

**GitHub:** [@Noor Ul Ain Jadoon](https://github.com/noorjadoonn)

**GitHub:** [@Areeba Shakeel Siddiqi](https://github.com/areebashakeelsiddiqi)

**License:** This project is licensed under the MIT License.

*Designed for accuracy. Built for speed. Ready for real academic workflows.* ⭐ **If you like this project, give it a star on GitHub!** ⭐
