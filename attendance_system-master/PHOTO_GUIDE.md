## How to Add Real Student Photos for Camera Mode

To use the camera mode with real face recognition, follow these steps:

### 1. Photo Requirements:
- **Clear, front-facing photos** of students
- **Good lighting** (avoid shadows on face)
- **High resolution** (at least 300x300 pixels)
- **One face per image**
- **JPG or PNG format**

### 2. Naming Convention:
Save photos in the `known_faces/` folder with this format:
```
student_name.jpg
```

Examples:
- `john_smith.jpg`
- `mary_johnson.jpg`  
- `alex_brown.jpg`

### 3. Example Photo Sources:
- School ID photos
- Passport-style photos
- Clear selfies with good lighting
- Screenshots from video calls (if clear)

### 4. Testing:
After adding photos, run:
```
.\run_attendance.bat
```
Choose option 2 for camera mode.

### 5. Troubleshooting:
If you see "Warning: No face found in [filename]":
- Check photo quality
- Ensure face is clearly visible
- Try a different photo of the same person
- Make sure there's only one face in the image

### Quick Demo:
If you just want to test the system without real photos, choose option 1 (Demo Mode) when running the batch file.