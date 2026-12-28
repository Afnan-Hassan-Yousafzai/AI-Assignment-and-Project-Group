# OMR Lab · Optical mark recognition

**Generate a paper quiz, scan a completed sheet and review the marked result.** OMR Lab combines a Flutter client with a Python grading service for 16- and 40-question layouts.

[Web app](https://omrlab.netlify.app) · [Sample sheets](sample/) · [Screenshots](demo/) · [Example workbooks](output/) · [Project archive](https://drive.google.com/drive/folders/17YDVrfsMMEI-sCtVNIqnZ_GXnhQvLySZ?usp=drive_link)

## A reproducible first review

Use a copy of a sample sheet with fictional student details. Mark two correct answers, one incorrect answer and leave the rest empty. Compare the highlighted result against the paper before inspecting the score. Repeat with a second quiz set to confirm the decoder selects the right key.

```mermaid
flowchart TD
    A[Quiz editor] --> B[PDF with QR data]
    B --> C[Completed sheet]
    C --> D[Camera or file upload]
    D --> E[Decode key and locate marks]
    E --> F[Score and annotate]
    F --> G[Individual review]
    F --> H[Batch workbook]
```

## Components

| Area | Implementation |
| --- | --- |
| Quiz creation | [Flutter editor](src/flutter-web-and-app-files/lib/create_quiz_screen.dart) and [PDF generator](src/flutter-web-and-app-files/lib/omr_pdf_generator.dart) |
| Capture | [16-question scanner](src/flutter-web-and-app-files/lib/omr_scanner_screen_16q.dart) and [standard scanner](src/flutter-web-and-app-files/lib/omr_scanner_screen.dart) |
| Browser workflow | [Web dashboard](src/flutter-web-and-app-files/lib/web_dashboard_screen.dart) |
| Grading | [FastAPI service](src/omr-server-files/main.py) with OpenCV, pyzbar, EasyOCR and pandas |

## Run the grading service

Install Python, the native ZBar library and a virtual environment. EasyOCR may need to download model files on first use.

```sh
cd src/omr-server-files
python -m venv .venv
# Activate the virtual environment in your shell.
python -m pip install -r requirements.txt
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

Open [local API docs](http://127.0.0.1:8000/docs) to inspect the multipart forms.

| POST route | Input | Output |
| --- | --- | --- |
| `/process-omr/` | One `file`, optional `qr_payload` and scoring parameters | Marked image, student fields and score breakdown |
| `/process-batch/` | Repeated `files` fields for images, PDFs or ZIP archives | Batch data and a base64-encoded Excel workbook |

Both routes accept `marks_per_q` and `negative_mark`. Review OCR output, faint marks and ambiguous answers manually before recording a grade.

## Run the client

From the repository root, use a compatible Flutter SDK and your own authorized Firebase configuration.

```sh
cd src/flutter-web-and-app-files
flutter pub get
flutter run -d chrome
```

The web dashboard targets the browser machine on port 8000. The mobile scanners reference a hosted backend. Confirm the destination before uploading. Use synthetic data and keep completed sheets and workbooks private.

## Project record

The original assignment report records **130/100**. The submission covers QR decoding, student information extraction, bubble detection, scoring and export. This score is an assignment result, not a measured recognition accuracy.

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

## Credits and license

Project credits: [Afnan Hassan](https://github.com/Afnan-Hassan-Yousafzai), [Noor Ul Ain Jadoon](https://github.com/noorjadoonn) and [Areeba Shakeel Siddiqi](https://github.com/areebashakeelsiddiqi). · [MIT License](LICENSE)

Include the copyright and permission notice in copies or substantial portions of the software. Third-party assets and dependencies retain their own terms.
