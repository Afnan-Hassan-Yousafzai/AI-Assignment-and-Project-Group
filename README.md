<div align="center">

# 🧠✨ OMR Lab — Smart OMR Checking System
### *Scan. Detect. Grade. Export. Done.*

<p align="center">
  A smart AI-powered OMR evaluation system for fast, accurate, and scalable quiz checking using <b>OCR + QR decoding + automatic grading + Excel report export</b>.
</p>

<p align="center">
  <img src="[https://img.shields.io/badge/Python-3.9+-3776AB?style=flat-square&logo=python&logoColor=white](https://img.shields.io/badge/Python-3.9+-3776AB?style=flat-square&logo=python&logoColor=white)" />
  <img src="[https://img.shields.io/badge/FastAPI-Backend-009688?style=flat-square&logo=fastapi&logoColor=white](https://img.shields.io/badge/FastAPI-Backend-009688?style=flat-square&logo=fastapi&logoColor=white)" />
  <img src="[https://img.shields.io/badge/OpenCV-Image_Processing-5C3EE8?style=flat-square&logo=opencv&logoColor=white](https://img.shields.io/badge/OpenCV-Image_Processing-5C3EE8?style=flat-square&logo=opencv&logoColor=white)" />
  <img src="[https://img.shields.io/badge/EasyOCR-Text_Detection-7B1FA2?style=flat-square](https://img.shields.io/badge/EasyOCR-Text_Detection-7B1FA2?style=flat-square)" />
  <img src="[https://img.shields.io/badge/PyMuPDF-PDF_Support-F57C00?style=flat-square](https://img.shields.io/badge/PyMuPDF-PDF_Support-F57C00?style=flat-square)" />
  <img src="[https://img.shields.io/badge/Docker-Ready-2496ED?style=flat-square&logo=docker&logoColor=white](https://img.shields.io/badge/Docker-Ready-2496ED?style=flat-square&logo=docker&logoColor=white)" />
  <img src="[https://img.shields.io/badge/Excel-Report_Export-217346?style=flat-square&logo=microsoft-excel&logoColor=white](https://img.shields.io/badge/Excel-Report_Export-217346?style=flat-square&logo=microsoft-excel&logoColor=white)" />
</p>

---

</div>

## 📌 Overview

**OMR Lab** is an intelligent OMR checking system that automatically processes uploaded answer sheets, detects the **student name** and **roll number** using OCR, reads the **answer key** from a QR code, checks the marked answers, calculates marks, assigns grades, and exports the final results into an **Excel report**.

This project is designed for **teachers, schools, academies, coaching centers, and testing environments** that need a faster and more reliable way to check OMR sheets without manual effort.

---

## ✨ What This System Does

- Processes a **single OMR image or PDF**
- Processes **multiple files in batch mode**
- Supports **ZIP uploads** containing images or PDFs
- Detects **student name** and **roll number** using OCR
- Reads **answer keys from QR codes**
- Supports both **16-question** and **40-question** formats
- Supports **negative marking**
- 🔐 **Secure Email Authentication:** Users register via email and receive a verification link (check the Spam/Junk folder if not in Inbox). Clicking the link securely verifies the account and redirects users straight to the login screen.
- 🔄 **Double Format Checking:** The system dynamically auto-detects and seamlessly evaluates both 16-question and 40-question OMR layouts in the same workflow.
- Supports **custom marks per question**
- Calculates: Correct answers, Incorrect answers, Unattempted answers, Score, Percentage, and Grade.
- Returns a **marked OMR image**
- Generates an **Excel report** with class summary

---

## 🔗 Live Access

| Platform | Link |
|---|---|
| 🌐 Web App | [Open OMR Lab Web App](https://omrlab.netlify.app) |
| 📱 Android APK | [Download OMR Lab APK](https://drive.google.com/file/d/1M-9wOpQinsvpd0QmeG6lq_rbW9ld7J1d/view?usp=drivesdk) |
| 🎥 Demo Video | [Watch Demo Video](https://drive.google.com/file/d/1y_luHk-qs8JwQzN1u0QvvRwbt_Ki4HKK/view?usp=drivesdk) |
| 📸 Screenshots | [View Screenshots Folder](https://github.com/Afnan-Hassan-Yousafzai/AI-Assignment-and-Project-Group/tree/main/sample) |
| 💻 GitHub Repo | [View Source Code](https://github.com/Afnan-Hassan-Yousafzai/AI-Assignment-and-Project-Group/) |

---

## 🎯 Core Features

| Feature | Description |
| :--- | :--- |
| 🖼️ **Single OMR Processing** | Upload one image or PDF and get the result instantly. |
| 📦 **Batch Processing** | Upload multiple files or a ZIP file for bulk checking. |
| 🔍 **OCR Extraction** | Detects student name and roll number from the sheet. |
| 📲 **QR-Based Answer Key** | Reads the answer key directly from a QR code. |
| 🧠 **Smart OMR Evaluation** | Automatically checks marked bubbles. |
| ➖ **Negative Marking** | Supports custom negative marking. |
| ⭐ **Custom Marks per Question** | Supports custom marks for each question. |
| 📊 **Excel Export** | Generates a complete `.xlsx` report. |
| 🔐 **Secure Auth Flow** | Registration via email, verification link, and smart redirect. |
| 🔄 **Double Format Checking** | System automatically detects and checks both 16-Q and 40-Q formats. |
| 🧾 **PDF + Image Support** | Supports JPG, PNG, JPEG, and PDF files. |
| 🏷️ **Quiz Metadata** | Tracks quiz name, set, class, and subject. |
| 🟢 **Visual Marking** | Highlights correct, incorrect, and invalid answers. |
| 🐳 **Docker Support** | Ready for containerized deployment. |

---

## 🧩 How the System Works

```mermaid
flowchart TD
    A[User uploads OMR sheet] --> B{File type}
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
    R --> T[Return JSON response]
    S --> T
```

### 🪄 Processing Logic in Simple Steps

1. **File Input:** The system reads the uploaded file (Image, PDF, or ZIP).
2. **OCR Detection:** The top part of the sheet is scanned using EasyOCR to detect Student Name and Roll Number.
3. **QR Decoding:** The QR code is decoded to extract Quiz Metadata, Set Information, and Answer Key.
4. **Sheet Format Detection:** Based on the QR payload, the system automatically decides whether the sheet is a 16-question or 40-question layout.
5. **Perspective Correction:** The OMR area is aligned properly using OpenCV contour detection.
6. **Bubble Analysis:** Checks the bubble area and decides if the response is a valid answer, blank, or invalid.
7. **Result Calculation:** Calculates correct/incorrect answers, final score, percentage, and grade.
8. **Final Output:** Returns Student Info, Wrong Question List, a visually Marked Image, and an Excel Report (in batch mode).

---

## 🧠 Supported Quiz Formats

✅ **40-Question Format**
A standard answer key string is used.
```text
Example: ABCDABCDABCDABCDABCDABCDABCDABCDABCDABCD
```

✅ **16-Question Format**
A split layout is used with Part-I and Part-II.
```text
Example: Quiz Name Set-A | Q1=A Q2=B Q3=C ... | Q9=D Q10=A ...
```

---

## 🏛️ Project Structure

```text
OMR-Lab/
├── backend/
│   ├── main.py
│   ├── requirements.txt
│   ├── Dockerfile
│   └── README.md
├── web/
│   ├── public/
│   ├── src/
│   ├── package.json
│   └── vite.config.js
├── mobile/
│   ├── apk/
│   │   └── omr-lab.apk
│   └── README.md
├── assets/
│   ├── screenshots/
│   ├── demo/
│   ├── banners/
│   └── icons/
├── docs/
├── .gitignore
├── LICENSE
└── README.md
```

---

## 🛠️ Tech Stack

| Category | Technology |
| :--- | :--- |
| **Backend** | Python 3.9, FastAPI, Uvicorn |
| **Image Processing & OMR** | OpenCV, NumPy, pyzbar |
| **OCR & Document Support** | EasyOCR, PyMuPDF |
| **Reporting** | Pandas, OpenPyXL |
| **Deployment** | Docker |

---

## 📡 Backend API Endpoints

| Method | Endpoint | Purpose |
| :--- | :--- | :--- |
| `POST` | `/process-omr/` | Process a single OMR image or PDF. |
| `POST` | `/process-batch/` | Process multiple files or ZIP uploads. |

### 🟢 `POST /process-omr/`
**Form Fields:**
* `file` *(Required)*: OMR image or PDF
* `qr_payload` *(Optional)*: Manual answer key fallback
* `negative_mark` *(Optional)*: Negative marks per wrong answer
* `marks_per_q` *(Optional)*: Marks per question

### 🟢 `POST /process-batch/`
**Form Fields:**
* `files` *(Required)*: Images, PDFs, or ZIP files
* `negative_mark`, `marks_per_q`, `class_name`, `subject_name` *(Optional)*

---

## 🧮 Grading Logic

| Percentage | Grade |
| :--- | :--- |
| 85 and above | A |
| 75 – 84.99 | B |
| 65 – 74.99 | C |
| 50 – 64.99 | D |
| Below 50 | F |

---

## 🚦 How to Get Started (Choose Your Path)

### 🌐 1. For Web Users (Quickest Access)
1. **Visit the Portal:** Go to [OMR Lab Web App](https://omrlab.netlify.app/).
2. **Secure Registration:** Sign up using your email address.
3. **Verify Account:** Check your inbox/spam for the verification link.
4. **Login & Grade:** Click the link, login, and start uploading OMR sheets!

### 📱 2. For Android Users (On-the-Go Scanning)
1. **Download the App:** [Download OMR Lab APK](https://drive.google.com/file/d/1M-9wOpQinsvpd0QmeG6lq_rbW9ld7J1d/view?usp=drivesdk).
2. **Install:** Locate the APK in your file manager and install it.
3. **Scan & Evaluate:** Login and use your phone's camera/gallery to process sheets.

### 💻 3. For Developers (Source Code & Local Setup)
```bash
# 1. Clone the Repository
git clone https://github.com/Afnan-Hassan-Yousafzai/AI-Assignment-and-Project-Group.git
cd AI-Assignment-and-Project-Group

# 2. Create a Virtual Environment (Windows)
python -m venv venv
venv\Scripts\activate
# For macOS/Linux: source venv/bin/activate

# 3. Install Dependencies
pip install --upgrade pip
pip install -r requirements.txt

# 4. Run the Server
uvicorn main:app --host 0.0.0.0 --port 7860 --reload
```
**Access APIs:** `http://127.0.0.1:7860/docs`

---

## 🐳 Docker Setup

```bash
# Build Docker Image
docker build -t omr-lab .

# Run Docker Container
docker run -p 7860:7860 omr-lab
```

### 📦 Dockerfile Explanation
* Uses `python:3.9-slim` as the base image.
* Installs required system packages: `libzbar0` (QR decoding), `libgl1`, `libglib2.0-0` (OpenCV).
* Exposes port `7860` and starts FastAPI via Uvicorn.

---

## 🧠 Code Walkthrough (main.py)

**Helper Functions:**
* `get_grade()`: Converts percentage into grade.
* `decode_answer_key()`: Reads QR code payload.
* `process_single_image()`: The core OMR pipeline (OCR, OpenCV processing, Perspective Transform, Bubble Scoring).

**Score Calculation:**
```python
score = (correct * marks_per_q) - (incorrect * negative_mark)
```

---

## 🧭 Visual Architecture

```mermaid
flowchart LR
    U[User / Teacher] --> W[Web App]
    U --> M[Android App]
    W --> API[FastAPI Backend]
    M --> API
    API --> OCR[EasyOCR]
    API --> QR[pyzbar QR Decoder]
    API --> CV[OpenCV OMR Engine]
    API --> PDF[PyMuPDF]
    API --> XLSX[Pandas + OpenPyXL]
    XLSX --> R[Excel Report]
    CV --> IMG[Marked OMR Image]
    API --> OUT[JSON Response]
```

---

## 🖥️ IDE Setup Guide

### VS Code Shortcuts
| Action | Windows / Linux | macOS |
| :--- | :--- | :--- |
| Open terminal | `Ctrl + \`` | `Cmd + \`` |
| Command palette | `Ctrl + Shift + P` | `Cmd + Shift + P` |

### PyCharm Shortcuts
| Action | Windows / Linux | macOS |
| :--- | :--- | :--- |
| Open terminal | `Alt + F12` | `Option + F12` |
| Run | `Shift + F10` | `Control + R` |

---

## 🧯 Troubleshooting

* **Module not found:** Run `pip install -r requirements.txt`.
* **QR code is not detected:** Ensure the QR code is clear, visible, and not blurry.
* **OCR gives wrong data:** Make sure the header has good lighting and is not cropped.
* **Docker build fails:** Ensure Docker Desktop is running and port 7860 is free.

---

## 🚀 Future Roadmap
- [ ] Admin dashboard & Student analytics
- [ ] Topic-wise performance report & CSV export
- [ ] Multi-page PDF support
- [ ] Cloud storage integration

---

## 👨‍💻 Author & License

**GitHub:** [@Afnan-Hassan-Yousafzai](https://github.com/Afnan-Hassan-Yousafzai)  
**License:** This project is licensed under the MIT License.

*Designed for accuracy. Built for speed. Ready for real academic workflows.* ⭐ **If you like this project, give it a star on GitHub!** ⭐
