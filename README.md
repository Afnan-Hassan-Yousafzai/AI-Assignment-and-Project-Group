# 📝 OMR Lab - Automated Optical Mark Recognition API

![Python](https://img.shields.io/badge/Python-3.9-blue?style=for-the-badge&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-009688?style=for-the-badge&logo=fastapi)
![OpenCV](https://img.shields.io/badge/OpenCV-Image_Processing-5C3EE8?style=for-the-badge&logo=opencv)
![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?style=for-the-badge&logo=docker)

OMR Lab is a high-performance, automated backend service designed to process and evaluate Optical Mark Recognition (OMR) sheets. Built with **FastAPI** and **OpenCV**, this server processes scanned images or PDFs of student quiz sheets, extracts student details via OCR, decodes answer keys via QR codes, and automatically grades the submissions.

🌐 **Frontend Web App:** [OMR Lab Portal](https://omrlab.netlify.app/)

---

## 🚀 How the System Works (Core Workflow)

This system eliminates manual grading by automating the entire pipeline:
1. **Document Intake:** Accepts individual images, PDFs, or bulk uploads (ZIP files).
2. **Data Extraction (OCR & QR):** - Uses `EasyOCR` to read the student's Name and Roll Number from the top header of the sheet.
   - Uses `pyzbar` to decode a QR code on the sheet which contains the Answer Key and Quiz Metadata (e.g., "Set-A", "16_Q" or "40_Q" format).
3. **Image Processing & Alignment:** Uses `OpenCV` to find the anchor points on the OMR sheet, performs a perspective warp to flatten the image, and aligns the bubbles perfectly into a grid.
4. **Bubble Detection & Scoring:** Analyzes the pixel density of each bubble to determine the student's selection. Checks for blank answers, multiple markings, and compares valid selections against the decoded answer key.
5. **Visual Feedback & Reporting:** Generates a marked base64 image (Green for correct, Red for incorrect, Orange for unattempted/invalid) and returns comprehensive JSON data. For batch processing, it instantly generates an Excel report with class averages, highest, and lowest scores.

---

## 📂 Project Structure

```text
📦 omr-server-files
 ┣ 📜 Dockerfile          # Configuration for containerizing the application.
 ┣ 📜 main.py             # Core FastAPI application, OpenCV logic, and endpoints.
 ┣ 📜 requirements.txt    # Python dependencies and libraries.
 ┗ 📜 README.md           # Project documentation.
