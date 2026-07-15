# Smart Attendance System

This is a Python-based Smart Attendance System that uses face recognition to automatically mark student attendance when they enter the classroom.

## Requirements

- Python 3.x
- OpenCV
- face-recognition
- fpdf
- pillow
- A webcam/camera

## Setup

1. Install the required packages:
   ```
   pip install opencv-python face-recognition fpdf pillow
   ```

2. **IMPORTANT**: Place REAL student photos in the `known_faces/` folder:
   - Each image should contain a clear, front-facing photo of a student
   - Name files as `student_name.jpg` or `student_name.png` (e.g., `john_smith.jpg`)
   - Use high-quality images with good lighting
   - One face per image
   - Supported formats: .jpg, .png

3. Run the system:

   **Option A: Easy way (recommended)**
   ```
   .\run_attendance.bat
   ```
   or
   ```
   .\run_attendance.ps1
   ```

   **Option B: Manual commands**
   ```
   # For demo mode (testing)
   ".\\.venv\\Scripts\\python.exe" attendance_system.py --demo
   
   # For real camera mode
   ".\\.venv\\Scripts\\python.exe" attendance_system.py
   ```

   **⚠️ Important**: Always use the full Python path from the virtual environment, not just `python`

## How it Works

- The system loads known student faces from the `known_faces/` folder.
- It starts monitoring the camera feed.
- When a known face is detected:
  - If before 9:00 AM, marks as Present.
  - If after 9:00 AM, marks as Late.
- Captures and saves the entry image.
- Press 'q' to stop monitoring and generate the PDF report.

## Output

- Captured images are saved in `captured_images/`.
- PDF report is saved in `reports/` as `Attendance_Report_<date>.pdf`.