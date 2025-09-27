from tkinter import *
from tkinter import filedialog
import tkinter as tk
from PIL import Image,ImageTk
import os

import numpy as np
from tensorflow.keras.preprocessing import image
import tensorflow as tf

model = tf.keras.models.load_model('weights.best.hdf5')

root=Tk()
root.title("Apple disease detection system")
root.geometry("1060x590+250+140")
root.config(bg="#c0c0c0")



def showimage():
    global filename
    filename=filedialog.askopenfilename(initialdir=os.getcwd(),title="Select image file",filetype=(("JPG File","*.jpg")
                                                                                                   ,("PNG file","*.png"),("All file ","how are you .txt")))
    img=Image.open(filename)
    img=ImageTk.PhotoImage(img)
    lbl.configure(image=img,width=250,height=250)
    lbl.image=img


def analysis():
    
    # img_path = '9.jpg'  # Replace with the path to your image
    img = image.load_img(filename, target_size=(224, 224))
    img = image.img_to_array(img)
    img = np.expand_dims(img, axis=0)  # Add a batch dimension
    img = img / 255.0  # Normalize pixel values




    prediction = model.predict(img)
    print(prediction)
    prediction1=format(prediction[0][0], 'f')
    prediction2=format(prediction[0][1], 'f')
    prediction3=format(prediction[0][2], 'f')
    prediction4=format(prediction[0][3], 'f')
    print(prediction1)
    print(prediction2)
    print(prediction3)
    print(prediction4)

    a=prediction1[:len(prediction1)-4]
    b=prediction2[:len(prediction2)-4]
    c=prediction3[:len(prediction3)-4]
    d=prediction4[:len(prediction4)-4]

    print(a)
    print(b)
    print(c)
    print(d)


    largest=max(a,b,c,d)
    print("largest number is :",largest)

    if b==largest:
        print("Apple is healthy")
        print(float(largest)*100)
        result1.config(text=f"The apple fruit appears to be healthy")
        result2.config(text=f"{float(largest)*100}%")
    else:
        print("It contain disease")
        result1.config(text=f"The apple fruit appears to be diseased.")    
        result2.config(text=f"{float(largest)*100}%")
    



def logout():
    root.destroy()



#icon
image_icon=PhotoImage(file="images/layer18.png")
root.iconphoto(False,image_icon)

#sidebackground
Backgroundimage=PhotoImage(file="images/backgroundimage.png")
Label(root,image=Backgroundimage,bg="#c0c0c0").place(x=-2,y=-2)



#logo
logoimage=PhotoImage(file="images/heading.png")
Label(root,image=logoimage,bg="#c0c0c0").place(x=540,y=50)

#select image background
selectimagebackground=PhotoImage(file="images/frame.png")
Label(root,image=selectimagebackground,bg="#c0c0c0").place(x=540,y=120)


#button

selectimage_button=PhotoImage(file="images/selectimage.png")
Button(root,image=selectimage_button,bd=0,bg="#c0c0c0",cursor='hand2',command=showimage).place(x=815,y=150)

analysisimage_button=PhotoImage(file="images/analysis.png")
Button(root,image=analysisimage_button,bd=0,bg="#c0c0c0",cursor='hand2',command=analysis).place(x=815,y=220)

logoutimage_button=PhotoImage(file="images/Logout.png")
Button(root,image=logoutimage_button,bd=0,bg="#c0c0c0",cursor='hand2',command=logout).place(x=815,y=290)


#footer
footer1=PhotoImage(file="images/footer1.png")
Label(root,image=footer1,bg="#c0c0c0").place(x=540,y=400)

footer2=PhotoImage(file="images/footer2.png")
Label(root,image=footer2,bg="#c0c0c0").place(x=540,y=500)


#first frame
f=Frame(root,bd=3,bg="black",width=240,height=240,relief=GROOVE)
f.place(x=550,y=126)

lbl=Label(f,bg="black")
lbl.place(x=10,y=0)


result1=Label(root,bg="#d8d58f")
result1.place(x=600,y=430)


result2=Label(root,bg="#f0e2cf")
result2.place(x=600,y=530)







root.mainloop()
