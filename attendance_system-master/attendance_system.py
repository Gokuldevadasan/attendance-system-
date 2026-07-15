# Smart Attendance System using Face Recognition
# This system monitors the classroom doorway using a camera, recognizes student faces,
# and marks attendance based on entry time (before or after 9:00 AM).

import cv2  # OpenCV for video capture and image processing
import face_recognition  # Library for face detection and recognition
import os  # For file and directory operations
from datetime import datetime  # For date and time handling
from fpdf import FPDF  # For generating PDF reports
import sys  # For command line arguments
import random  # For demo mode

# Define directory paths for organization
KNOWN_FACES_DIR = 'known_faces'  # Folder containing images of known students
CAPTURED_IMAGES_DIR = 'captured_images'  # Folder to save captured entry images
REPORTS_DIR = 'reports'  # Folder to save generated PDF reports

# Function to load and encode known student faces from the known_faces directory
def load_known_faces():
    """
    Loads images of known students from the known_faces directory,
    encodes their faces using face_recognition, and returns lists of encodings and names.
    Assumes each image file is named as 'student_name.jpg' or 'student_name.png'.
    """
    known_encodings = []  # List to store face encodings
    known_names = []  # List to store corresponding student names

    # Iterate through all files in the known_faces directory
    for filename in os.listdir(KNOWN_FACES_DIR):
        # Check if the file is a valid image format (including .jpeg)
        if filename.lower().endswith(('.jpg', '.jpeg', '.png')):
            # Extract student name from filename (without extension)
            name = os.path.splitext(filename)[0]
            image_path = os.path.join(KNOWN_FACES_DIR, filename)

            try:
                # Load the image and get face encodings
                image = face_recognition.load_image_file(image_path)
                encodings = face_recognition.face_encodings(image)

                # If at least one face encoding is found, add it to the lists
                if encodings:
                    known_encodings.append(encodings[0])  # Use the first encoding
                    known_names.append(name)
                    print(f"Successfully loaded face for {name}")
                else:
                    print(f"Warning: No face found in {filename}")
            except Exception as e:
                print(f"Error loading {filename}: {e}")

    return known_encodings, known_names

# Function to generate a PDF report of attendance
def generate_pdf(present_students, late_students, report_date):
    """
    Generates a PDF report with sections for Present Students and Late Comers,
    including student names, entry times, and captured images.
    Saves the PDF as 'Attendance_Report_<date>.pdf' in the reports directory.
    """
    pdf = FPDF()  # Create a new PDF object
    pdf.add_page()  # Add a page to the PDF
    pdf.set_font("Arial", size=16)  # Set font and size

    # Add report title
    pdf.cell(200, 10, txt=f"Attendance Report - {report_date}", ln=True, align='C')

    # Section for Present Students
    pdf.set_font("Arial", size=14)
    pdf.cell(200, 10, txt="Present Students", ln=True, align='L')
    pdf.set_font("Arial", size=12)

    for student in present_students:
        # Add student details
        pdf.cell(200, 10, txt=f"Name: {student['name']}, Time: {student['time']}", ln=True)
        # Add captured image (resize to 50x50) if it exists
        if os.path.exists(student['image_path']):
            try:
                pdf.image(student['image_path'], w=50, h=50)
            except:
                pdf.cell(200, 10, txt="[Image not available]", ln=True)
        pdf.ln(10)  # Add some space

    # Section for Late Comers
    pdf.set_font("Arial", size=14)
    pdf.cell(200, 10, txt="Late Comers", ln=True, align='L')
    pdf.set_font("Arial", size=12)

    for student in late_students:
        # Add student details
        pdf.cell(200, 10, txt=f"Name: {student['name']}, Time: {student['time']}", ln=True)
        # Add captured image if it exists
        if os.path.exists(student['image_path']):
            try:
                pdf.image(student['image_path'], w=50, h=50)
            except:
                pdf.cell(200, 10, txt="[Image not available]", ln=True)
        pdf.ln(10)  # Add some space

    # Save the PDF to the reports directory
    report_filename = f"Attendance_Report_{report_date}.pdf"
    report_path = os.path.join(REPORTS_DIR, report_filename)
    pdf.output(report_path)
    print(f"PDF report generated: {report_path}")

# Function to run demo mode with sample data
def demo_mode():
    """
    Runs a demonstration mode that generates sample attendance data
    without requiring a camera or real face recognition.
    """
    print("Running in DEMO mode - generating sample attendance data...")
    
    # Sample student data
    demo_students = ["Alice Johnson", "Bob Smith", "Charlie Brown", "Diana Prince", "Eve Wilson"]
    
    # Lists to store attendance records
    present_students = []
    late_students = []
    
    # Generate sample attendance data
    for i, name in enumerate(demo_students):
        # Random time generation for demo
        if i < 3:  # First 3 students are on time
            hour = random.randint(8, 8)  # 8 AM
            minute = random.randint(30, 59)
        else:  # Last 2 students are late
            hour = random.randint(9, 10)  # 9-10 AM
            minute = random.randint(0, 59)
        
        demo_time = datetime.strptime(f"{hour:02d}:{minute:02d}:00", '%H:%M:%S').time()
        current_date = datetime.now().date()
        
        # Create a simple colored image for demo
        import numpy as np
        demo_image = np.random.randint(0, 255, (100, 100, 3), dtype=np.uint8)
        image_filename = f"demo_{name.replace(' ', '_')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
        image_path = os.path.join(CAPTURED_IMAGES_DIR, image_filename)
        cv2.imwrite(image_path, demo_image)
        
        # Determine if present or late
        nine_am = datetime.strptime('09:00:00', '%H:%M:%S').time()
        if demo_time <= nine_am:
            present_students.append({
                'name': name,
                'date': current_date,
                'time': demo_time,
                'image_path': image_path
            })
            print(f"{name} marked as Present at {demo_time}")
        else:
            late_students.append({
                'name': name,
                'date': current_date,
                'time': demo_time,
                'image_path': image_path
            })
            print(f"{name} marked as Late at {demo_time}")
    
    # Generate the PDF report
    report_date = datetime.now().date()
    generate_pdf(present_students, late_students, report_date)

# Main function to run the attendance system
def main():
    # Check if demo mode is requested
    if len(sys.argv) > 1 and sys.argv[1] == '--demo':
        demo_mode()
        return
    
    # Load known faces and their encodings
    known_encodings, known_names = load_known_faces()
    print(f"Loaded {len(known_names)} known faces.")
    
    # If no known faces loaded, suggest demo mode
    if len(known_names) == 0:
        print("\nNo known faces found in the 'known_faces' folder.")
        print("Please add real student photos to the 'known_faces' folder,")
        print("or run in demo mode with: python attendance_system.py --demo")
        return

    # Lists to store attendance records
    present_students = []  # Students who arrived on or before 9:00 AM
    late_students = []  # Students who arrived after 9:00 AM
    recognized_today = set()  # Set to track recognized students (prevent duplicates)

    # Define the cutoff time (9:00 AM)
    nine_am = datetime.strptime('09:00:00', '%H:%M:%S').time()

    # Start video capture from the default camera (index 0)
    cap = cv2.VideoCapture(0)
    
    # Check if camera is available
    if not cap.isOpened():
        print("Error: Could not access camera. Please check your camera connection.")
        print("Run in demo mode with: python attendance_system.py --demo")
        return

    print("Starting attendance monitoring. Press 'q' to stop and generate report.")

    while True:
        # Capture a frame from the camera
        ret, frame = cap.read()
        if not ret:
            print("Failed to capture frame. Exiting.")
            break

        # Convert frame to RGB (required by face_recognition)
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # Detect face locations and encodings in the current frame
        face_locations = face_recognition.face_locations(rgb_frame)
        face_encodings = face_recognition.face_encodings(rgb_frame, face_locations)

        # Process each detected face
        for face_encoding, face_location in zip(face_encodings, face_locations):
            # Compare the face encoding with known encodings
            matches = face_recognition.compare_faces(known_encodings, face_encoding)
            name = "Unknown"  # Default name if no match

            # If a match is found, get the student's name
            if True in matches:
                first_match_index = matches.index(True)
                name = known_names[first_match_index]

                # Check if this student has already been recognized today
                if name not in recognized_today:
                    recognized_today.add(name)  # Mark as recognized

                    # Get current date and time
                    now = datetime.now()
                    current_time = now.time()
                    current_date = now.date()

                    # Extract the face region from the frame
                    top, right, bottom, left = face_location
                    face_image = frame[top:bottom, left:right]

                    # Save the captured face image
                    image_filename = f"{name}_{now.strftime('%Y%m%d_%H%M%S')}.jpg"
                    image_path = os.path.join(CAPTURED_IMAGES_DIR, image_filename)
                    cv2.imwrite(image_path, face_image)

                    # Determine if the student is present or late based on time
                    if current_time <= nine_am:
                        # Add to present list
                        present_students.append({
                            'name': name,
                            'date': current_date,
                            'time': current_time,
                            'image_path': image_path
                        })
                        print(f"{name} marked as Present at {current_time}")
                    else:
                        # Add to late list
                        late_students.append({
                            'name': name,
                            'date': current_date,
                            'time': current_time,
                            'image_path': image_path
                        })
                        print(f"{name} marked as Late at {current_time}")

        # Display the current frame in a window
        cv2.imshow('Smart Attendance System', frame)

        # Check for 'q' key press to exit the loop
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Release the camera and close all OpenCV windows
    cap.release()
    cv2.destroyAllWindows()

    # Generate the PDF report after monitoring stops
    report_date = datetime.now().date()
    generate_pdf(present_students, late_students, report_date)

# Run the main function if the script is executed directly
if __name__ == "__main__":
    main()