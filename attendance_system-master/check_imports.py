import sys, importlib
print('Python:', sys.executable)
print(sys.version)
names = ['cv2', 'face_recognition', 'dlib', 'fpdf', 'PIL']
for n in names:
    try:
        importlib.import_module(n)
        print(n + ' OK')
    except Exception as e:
        print(n + ' ERROR:', type(e).__name__, e)
