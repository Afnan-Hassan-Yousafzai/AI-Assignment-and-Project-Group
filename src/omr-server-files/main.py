from fastapi import FastAPI, File, UploadFile, Form
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
import cv2
import fitz  
import numpy as np
import easyocr
import zipfile
import pandas as pd
import io
import base64
import re
from datetime import datetime
from pyzbar.pyzbar import decode
from typing import List

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

reader = easyocr.Reader(['en'], gpu=False)

def get_grade(percentage):
    if percentage >= 85: return "A"
    elif percentage >= 75: return "B"
    elif percentage >= 65: return "C"
    elif percentage >= 50: return "D"
    else: return "F"

def decode_answer_key(image):
    decoded_objects = decode(image)
    if not decoded_objects: return {"success": False}
    raw_payload = decoded_objects[0].data.decode('utf-8')
    try:
        if "Part-I" in raw_payload:
            parts = raw_payload.split('|')
            meta_header = parts[0].strip()
            def extract(text): return {int(q): ans for q, ans in re.findall(r'Q(\d+)=([A-D])', text)}
            p1 = extract(parts[1]) if len(parts) > 1 else {}
            p2 = extract(parts[2]) if len(parts) > 2 else {}
            return {"success": True, "type": "16_Q", "part1": p1, "part2": p2, "raw": raw_payload, "meta": meta_header}
        else:
            ans_part = raw_payload.split(':')[1].strip() if ':' in raw_payload else raw_payload
            return {"success": True, "type": "40_Q", "answers": ans_part, "raw": raw_payload, "meta": "Standard Quiz"}
    except:
        return {"success": False, "raw": raw_payload}

def process_single_image(img, expected_qr=None, negative_mark=0.0, marks_per_q=1.0):
    try:
        h, w, _ = img.shape
        
        ocr_roi = img[int(h * 0.15):int(h * 0.28), 0:w]
        ocr_results = reader.readtext(ocr_roi, detail=0)
        raw_ocr_text = " ".join(ocr_results).upper()
        
        roll_match = re.search(r'ROLL\s*NO[\s:\-]*([A-Z0-9\-]+)', raw_ocr_text)
        if not roll_match: roll_match = re.search(r'([A-Z]{2}\d{2}-[A-Z]{3}-\d{3})', raw_ocr_text)
        roll_no = roll_match.group(1).strip() if roll_match else "Unknown"
        
        name_match = re.search(r'NAME[\s:\-]*(.*?)(?:ROLL|$)', raw_ocr_text)
        student_name = name_match.group(1).strip() if name_match else "Not Detected"
        student_name = re.sub(r'[_]+', '', student_name).strip()
        if not student_name: student_name = "Not Detected"

        qr_info = decode_answer_key(img)
        is_16q = False
        answer_key = "A" * 40
        total_questions = 40
        raw_payload = expected_qr if expected_qr else "N/A"
        quiz_identifier = "Unknown Quiz"
        set_identifier = "Set-A"

        if qr_info["success"]:
            raw_payload = qr_info["raw"]
            header_meta = qr_info.get("meta", "")
            set_match = re.search(r'Set-([A-Z])', header_meta, re.IGNORECASE)
            if set_match: set_identifier = f"Set-{set_match.group(1).upper()}"
            quiz_identifier = header_meta.replace(set_identifier, "").strip()

            if qr_info.get("type") == "16_Q":
                is_16q = True
                p1_vals = list(qr_info.get("part1", {}).values())
                p2_vals = list(qr_info.get("part2", {}).values())
                while len(p1_vals) < 8: p1_vals.append("A")
                while len(p2_vals) < 8: p2_vals.append("A")
                answer_key = "".join(p1_vals[:8] + p2_vals[:8])
                total_questions = 16
            else:
                answer_key = qr_info.get("answers", "A" * 40)
                total_questions = len(answer_key) if len(answer_key) > 0 else 40

        if not qr_info["success"] and expected_qr:
            raw_payload = expected_qr
            if "Part-I" in expected_qr:
                is_16q = True; total_questions = 16
                parts = expected_qr.split('|')
                quiz_identifier = parts[0].strip()
                p1 = {int(q): ans for q, ans in re.findall(r'Q(\d+)=([A-D])', parts[1] if len(parts)>1 else "")}
                p2 = {int(q): ans for q, ans in re.findall(r'Q(\d+)=([A-D])', parts[2] if len(parts)>2 else "")}
                answer_key = "".join(list(p1.values()) + list(p2.values()))
                if len(answer_key) < 16: answer_key = "A" * 16

        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        blurred = cv2.GaussianBlur(gray, (5, 5), 0)
        edged = cv2.Canny(blurred, 30, 120)
        contours, _ = cv2.findContours(edged, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        if not contours: return {"error": "ANCHORS_NOT_FOUND"}

        largest_contour = max(contours, key=cv2.contourArea)
        pts = largest_contour.reshape(-1, 2)
        s = pts.sum(axis=1); diff = np.diff(pts, axis=1)
        tl, br = pts[np.argmin(s)], pts[np.argmax(s)]
        tr, bl = pts[np.argmin(diff)], pts[np.argmax(diff)]

        grid_W, grid_H = 800, 350
        header_H = 350
        src_pts = np.array([tl, tr, br, bl], dtype="float32")
        dst_pts = np.array([[0, header_H], [grid_W - 1, header_H], [grid_W - 1, header_H + grid_H - 1], [0, header_H + grid_H - 1]], dtype="float32")
        matrix = cv2.getPerspectiveTransform(src_pts, dst_pts)
        warped_full = cv2.warpPerspective(img, matrix, (grid_W, header_H + grid_H))
        
        warped_grid = warped_full[header_H:header_H + grid_H, 0:grid_W]
        gray_grid = cv2.cvtColor(warped_grid, cv2.COLOR_BGR2GRAY)
        _, thresh = cv2.threshold(gray_grid, 0, 255, cv2.THRESH_BINARY_INV | cv2.THRESH_OTSU)

        if is_16q:
            option_u_ratios = [
                [0.147, 0.189, 0.231, 0.273], 
                [0.618, 0.660, 0.702, 0.744]
            ]
            start_v, step_v, bubble_radius = 0.202, 0.096, 8 
        else:
            option_u_ratios = [[0.0931, 0.1233, 0.1535, 0.1837], [0.3452, 0.3754, 0.4056, 0.4358], [0.5973, 0.6275, 0.6577, 0.6879], [0.8494, 0.8796, 0.9098, 0.9400]]
            start_v, step_v, bubble_radius = 0.0977, 0.0866, 8 

        correct_count = 0
        incorrect_count = 0
        unattempted_count = 0
        wrong_qs = []
        student_responses = {}

        for q in range(total_questions):
            if is_16q:
                col = 0 if q < 8 else 1
                row = q % 8
            else:
                col, row = q // 10, q % 10
                if col >= 4: break

            v = start_v + (row * step_v)
            pixel_counts = []
            for opt_idx in range(4):
                u = option_u_ratios[col][opt_idx]
                cx, cy = int(u * grid_W), int(v * grid_H)
                x0, y0 = max(0, cx - bubble_radius), max(0, cy - bubble_radius)
                w0, h0 = min(grid_W - x0, bubble_radius * 2), min(grid_H - y0, bubble_radius * 2)
                roi = thresh[y0:y0+h0, x0:x0+w0]
                pixel_counts.append((opt_idx, cv2.countNonZero(roi)))

            pixel_counts.sort(key=lambda x: x[1], reverse=True)
            best_opt_idx, best_pixels = pixel_counts[0]
            second_opt_idx, second_pixels = pixel_counts[1]
            correct_ans = answer_key[q] if q < len(answer_key) else "A"
            
            if best_pixels < 25:
                selected_idx = -1
                student_responses[q] = "Blank"
                unattempted_count += 1
            else:
                selected_idx = best_opt_idx if (best_pixels - second_pixels) > 35 else -1
                if selected_idx == -1:
                    student_responses[q] = "Multiple/Invalid"
                    incorrect_count += 1
                else:
                    student_responses[q] = chr(65 + selected_idx)
            
            draw_idx = selected_idx if selected_idx != -1 else (ord(correct_ans) - 65)
            draw_idx = max(0, min(3, draw_idx)) 
            target_u = option_u_ratios[col][draw_idx]
            
            x_nudge = 5 if not is_16q else 0
            y_nudge = 2 if not is_16q else 0
            
            draw_cx = int(target_u * grid_W) + x_nudge
            draw_cy = int(v * grid_H) + header_H + y_nudge
            draw_radius = 12 if is_16q else 10

            if selected_idx != -1 and chr(65 + selected_idx) == correct_ans:
                correct_count += 1
                cv2.circle(warped_full, (draw_cx, draw_cy), draw_radius, (0, 220, 0), -1)
            elif selected_idx != -1:
                wrong_qs.append(q + 1)
                incorrect_count += 1
                cv2.circle(warped_full, (draw_cx, draw_cy), draw_radius, (0, 0, 255), -1)
            else:
                cv2.circle(warped_full, (draw_cx, draw_cy), draw_radius, (0, 165, 255), 2)

        raw_score = (correct_count * marks_per_q) - (incorrect_count * negative_mark)
        final_score = max(0.0, raw_score)
        max_possible_marks = total_questions * marks_per_q
        percentage = (final_score / max_possible_marks) * 100 if max_possible_marks > 0 else 0
        
        _, buffer = cv2.imencode('.jpg', warped_full)
        return {
            "success": True, "name": student_name, "roll_no": roll_no, "score": final_score,
            "correct": correct_count, "incorrect": incorrect_count, "unattempted": unattempted_count,
            "total_marks": max_possible_marks, "percentage": round(percentage, 2), "grade": get_grade(percentage),
            "wrong_qs": wrong_qs, "raw_payload": raw_payload, "quiz_id": quiz_identifier, "set_id": set_identifier,
            "is_16q": is_16q, "student_responses": student_responses,
            "marked_image": base64.b64encode(buffer).decode('utf-8')
        }
    except Exception as e: return {"success": False, "error": str(e)}

@app.post("/process-omr/")
async def process_omr_endpoint(file: UploadFile = File(...), qr_payload: str = Form(None), negative_mark: float = Form(0.0), marks_per_q: float = Form(1.0)):
    try:
        contents = await file.read()
        if file.filename.lower().endswith('.pdf'):
            doc = fitz.open(stream=contents, filetype="pdf")
            pix = doc.load_page(0).get_pixmap(dpi=200) 
            img_array = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, pix.n)
            img = cv2.cvtColor(img_array, cv2.COLOR_RGBA2BGR if pix.n == 4 else cv2.COLOR_RGB2BGR)
        else:
            img = cv2.imdecode(np.frombuffer(contents, np.uint8), cv2.IMREAD_COLOR)
            
        result = process_single_image(img, expected_qr=qr_payload, negative_mark=negative_mark, marks_per_q=marks_per_q)
        return JSONResponse(content=result)
    except Exception as e: return JSONResponse(content={"success": False, "error": str(e)})

@app.post("/process-batch/")
async def process_batch_endpoint(
    files: List[UploadFile] = File(...), 
    negative_mark: float = Form(0.0), 
    marks_per_q: float = Form(1.0),
    class_name: str = Form("Unknown Class"),
    subject_name: str = Form("Unknown Subject")
):
    results = []
    quiz_name_for_file = "Batch_Quiz"

    for file in files:
        contents = await file.read()
        filename = file.filename.lower()
        if filename.endswith(('.png', '.jpg', '.jpeg')):
            img = cv2.imdecode(np.frombuffer(contents, np.uint8), cv2.IMREAD_COLOR)
            res = process_single_image(img, negative_mark=negative_mark, marks_per_q=marks_per_q)
            res['filename'] = file.filename
            results.append(res)
        elif filename.endswith('.pdf'):
            doc = fitz.open(stream=contents, filetype="pdf")
            pix = doc.load_page(0).get_pixmap()
            img = cv2.imdecode(np.frombuffer(pix.tobytes("png"), np.uint8), cv2.IMREAD_COLOR)
            res = process_single_image(img, negative_mark=negative_mark, marks_per_q=marks_per_q)
            res['filename'] = file.filename
            results.append(res)
        # Process ZIP properly internally
        elif filename.endswith('.zip'):
            with zipfile.ZipFile(io.BytesIO(contents)) as z:
                for z_filename in z.namelist():
                    z_data = z.read(z_filename)
                    if z_filename.lower().endswith(('.png', '.jpg', '.jpeg')):
                        img = cv2.imdecode(np.frombuffer(z_data, np.uint8), cv2.IMREAD_COLOR)
                        res = process_single_image(img, negative_mark=negative_mark, marks_per_q=marks_per_q)
                        res['filename'] = z_filename
                        results.append(res)
                    elif z_filename.lower().endswith('.pdf'):
                        doc = fitz.open(stream=z_data, filetype="pdf")
                        img = cv2.imdecode(np.frombuffer(doc.load_page(0).get_pixmap().tobytes("png"), np.uint8), cv2.IMREAD_COLOR)
                        res = process_single_image(img, negative_mark=negative_mark, marks_per_q=marks_per_q)
                        res['filename'] = z_filename
                        results.append(res)

    if not results: return JSONResponse(content={"success": False, "error": "No valid images."})

    excel_rows = []
    for r in results:
        if not r.get("success"): continue
        quiz_name_for_file = r.get("quiz_id", "Quiz")
        
        row_data = {
            "Quiz": r.get("quiz_id", "Quiz"),
            "Set": r.get("set_id", "Set-A"),
            "Class": class_name,
            "Subject": subject_name,
            "Name": r.get("name", "Unknown"),
            "Reg No": r.get("roll_no", "Unknown")
        }
        
        responses = r.get("student_responses", {})
        if r.get("is_16q", False):
            for q in range(8): row_data[f"Part1_Q{q+1:02d}"] = responses.get(q, "Blank")
            for q in range(8): row_data[f"Part2_Q{q+1:02d}"] = responses.get(q+8, "Blank")
        else:
            for q in range(r.get("total", 40)): row_data[f"Q{q+1:02d}"] = responses.get(q, "Blank")

        row_data.update({
            "Correct": r.get("correct", 0),
            "Incorrect": r.get("incorrect", 0),
            "Unattempted": r.get("unattempted", 0),
            "Total Marks": r.get("score", 0),
            "Percentage": r.get("percentage", 0),
            "Grade": r.get("grade", "F")
        })
        excel_rows.append(row_data)

    df = pd.DataFrame(excel_rows)
    
    if not df.empty:
        avg_row = {col: "" for col in df.columns}
        avg_row.update({"Quiz": "CLASS AVERAGE", "Total Marks": df["Total Marks"].mean(), "Percentage": df["Percentage"].mean()})
        
        max_row = {col: "" for col in df.columns}
        max_row.update({"Quiz": "HIGHEST SCORE", "Total Marks": df["Total Marks"].max(), "Percentage": df["Percentage"].max()})
        
        min_row = {col: "" for col in df.columns}
        min_row.update({"Quiz": "LOWEST SCORE", "Total Marks": df["Total Marks"].min(), "Percentage": df["Percentage"].min()})
        
        df = pd.concat([df, pd.DataFrame([avg_row, max_row, min_row])], ignore_index=True)

    excel_buffer = io.BytesIO()
    df.to_excel(excel_buffer, index=False)
    excel_buffer.seek(0)
    
    timestamp_str = datetime.now().strftime("%Y%m%d_%H%M%S")
    download_filename = f"{quiz_name_for_file.replace(' ', '_')}_{timestamp_str}.xlsx"

    return JSONResponse(content={
        "success": True,
        "data": results,
        "excel_file": base64.b64encode(excel_buffer.getvalue()).decode('utf-8'),
        "download_name": download_filename
    })