import tkinter as tk
from tkinter import filedialog, ttk
from tkinter import *
from PIL import ImageTk, Image
import numpy as np
from keras.models import load_model

# Load the trained model to classify sign
model = load_model('traffic_classifier.h5')

# Dictionary to label all traffic signs class
classes = { 
    1:'Speed limit (20km/h)',
    2:'Speed limit (30km/h)', 
    3:'Speed limit (50km/h)', 
    4:'Speed limit (60km/h)', 
    5:'Speed limit (70km/h)', 
    6:'Speed limit (80km/h)', 
    7:'End of speed limit (80km/h)', 
    8:'Speed limit (100km/h)', 
    9:'Speed limit (120km/h)', 
    10:'No passing', 
    11:'No passing veh over 3.5 tons', 
    12:'Right-of-way at intersection', 
    13:'Priority road', 
    14:'Yield', 
    15:'Stop', 
    16:'No vehicles', 
    17:'Veh > 3.5 tons prohibited', 
    18:'No entry', 
    19:'General caution', 
    20:'Dangerous curve left', 
    21:'Dangerous curve right', 
    22:'Double curve', 
    23:'Bumpy road', 
    24:'Slippery road', 
    25:'Road narrows on the right', 
    26:'Road work', 
    27:'Traffic signals', 
    28:'Pedestrians', 
    29:'Children crossing', 
    30:'Bicycles crossing', 
    31:'Beware of ice/snow',
    32:'Wild animals crossing', 
    33:'End speed + passing limits', 
    34:'Turn right ahead', 
    35:'Turn left ahead', 
    36:'Ahead only', 
    37:'Go straight or right', 
    38:'Go straight or left', 
    39:'Keep right', 
    40:'Keep left', 
    41:'Roundabout mandatory', 
    42:'End of no passing', 
    43:'End no passing veh > 3.5 tons' 
}

# Initialize GUI with modern styling
top = tk.Tk()
top.geometry('900x700')
top.title('Traffic Sign Classifier')
top.configure(background='#f0f5ff')
top.resizable(True, True)

# Set application icon (if you have one)
# top.iconphoto(False, tk.PhotoImage(file='icon.png'))

# Custom styles
style = ttk.Style()
style.configure('TButton', font=('Arial', 12), padding=10)
style.configure('Title.TLabel', font=('Arial', 20, 'bold'), background='#f0f5ff', foreground='#2c3e50')
style.configure('Result.TLabel', font=('Arial', 16, 'bold'), background='#f0f5ff', foreground='#2c3e50')

# Create main frame
main_frame = Frame(top, bg='#f0f5ff')
main_frame.pack(fill=BOTH, expand=True, padx=20, pady=20)

# Header with title
header_frame = Frame(main_frame, bg='#f0f5ff')
header_frame.pack(fill=X, pady=(0, 20))

title_label = Label(header_frame, text="🚦 Traffic Sign Classifier", 
                   font=('Arial', 24, 'bold'), bg='#f0f5ff', fg='#2c3e50')
title_label.pack(pady=10)

subtitle_label = Label(header_frame, text="Upload an image of a traffic sign to classify it", 
                      font=('Arial', 14), bg='#f0f5ff', fg='#7f8c8d')
subtitle_label.pack()

# Image display area
image_frame = Frame(main_frame, bg='white', relief=tk.RAISED, bd=2)
image_frame.pack(fill=BOTH, expand=True, pady=(0, 10))

placeholder_text = Label(image_frame, text="Upload an image to begin", 
                        font=('Arial', 14), fg='#95a5a6', bg='white')
placeholder_text.pack(expand=True)

sign_image = Label(image_frame, bg='white')
sign_image.pack(expand=True)

# Result area
result_frame = Frame(main_frame, bg='#f0f5ff')
result_frame.pack(fill=X, pady=(0, 20))

result_title = Label(result_frame, text="Classification Result:", 
                    font=('Arial', 16, 'bold'), bg='#f0f5ff', fg='#2c3e50')
result_title.pack(anchor=W)

label = Label(result_frame, text="No image classified yet", 
             font=('Arial', 14), bg='#f0f5ff', fg='#3498db', wraplength=600)
label.pack(fill=X, pady=(5, 0))

# Button frame
button_frame = Frame(main_frame, bg='#f0f5ff')
button_frame.pack(fill=X, pady=(0, 10))

def classify(file_path):
    try:
        image = Image.open(file_path)
        image = image.resize((30, 30))
        image = np.expand_dims(image, axis=0)
        image = np.array(image)
        
        # Use model.predict instead of predict_classes (deprecated)
        predictions = model.predict(image)
        pred = np.argmax(predictions, axis=1)[0]
        
        sign = classes[pred + 1]
        label.configure(text=sign, fg="#27aea5")
        
        # Update confidence percentage
        confidence = round(predictions[0][pred] * 100, 2)
        confidence_label.configure(text=f"Confidence: {confidence}%", fg="#0f7474")
        
    except Exception as e:
        label.configure(text=f"Error: {str(e)}", fg='#e74c3c')
        confidence_label.configure(text="")

def show_classify_button(file_path):
    # Remove any existing classify button
    for widget in button_frame.winfo_children():
        if isinstance(widget, Button) and widget["text"] == "Classify Image":
            widget.destroy()
    
    # Create new classify button
    classify_btn = Button(button_frame, text="Classify Image", 
                         command=lambda: classify(file_path),
                         font=('Arial', 12, 'bold'),
                         bg="#0e757f", fg='white',
                         activebackground="#1c858d",
                         padx=20, pady=10,
                         cursor="hand2")
    classify_btn.pack(side=RIGHT, padx=(10, 0))

def upload_image():
    try:
        file_path = filedialog.askopenfilename(
            title="Select a traffic sign image",
            filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp")]
        )
        
        if not file_path:
            return
            
        uploaded = Image.open(file_path)
        # Calculate aspect ratio preserving size
        width, height = uploaded.size
        max_size = (400, 400)
        
        if width > max_size[0] or height > max_size[1]:
            ratio = min(max_size[0]/width, max_size[1]/height)
            new_size = (int(width * ratio), int(height * ratio))
            uploaded = uploaded.resize(new_size, Image.Resampling.LANCZOS)
        else:
            uploaded = uploaded.copy()
            
        im = ImageTk.PhotoImage(uploaded)
        
        # Remove placeholder text
        placeholder_text.pack_forget()
        
        sign_image.configure(image=im)
        sign_image.image = im
        label.configure(text='Ready to classify')
        confidence_label.configure(text="")
        
        show_classify_button(file_path)
        
    except Exception as e:
        label.configure(text=f"Error loading image: {str(e)}", fg='#e74c3c')

# Confidence label
confidence_label = Label(result_frame, text="", 
                        font=('Arial', 12), bg='#f0f5ff', fg='#3498db')
confidence_label.pack(fill=X, pady=(5, 0))

# Upload button
upload_btn = Button(button_frame, text="Upload Image", 
                   command=upload_image,
                   font=('Arial', 12, 'bold'),
                   bg="#2eccaf", fg='white',
                   activebackground="#27ae9e",
                   padx=20, pady=10,
                   cursor="hand2")
upload_btn.pack(side=LEFT)

# Footer
footer_frame = Frame(main_frame, bg='#f0f5ff')
footer_frame.pack(fill=X, pady=(20, 0))

footer_text = Label(footer_frame, text="Traffic Sign Classification System", 
                   font=('Arial', 10), bg='#f0f5ff', fg='#7f8c8d')
footer_text.pack(side=LEFT)

# Center the window on screen
top.update_idletasks()
x = (top.winfo_screenwidth() // 2) - (top.winfo_width() // 2)
y = (top.winfo_screenheight() // 2) - (top.winfo_height() // 2)
top.geometry('+{}+{}'.format(x, y))

top.mainloop()