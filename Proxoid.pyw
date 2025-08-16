import numpy
import cv2
import ctypes
import tkinter
import pyttsx3
from tkinter import messagebox

parent = tkinter.Tk() # Create the object
parent.overrideredirect(1) # Avoid it appearing and then disappearing quickly
parent.withdraw()
user32 = ctypes.windll.user32
engine = pyttsx3.init("sapi5")
x=cv2.VideoCapture(0,cv2.CAP_DSHOW)

def change_res(width, height):
    x.set(3, width)
    x.set(4, height)
    
eye_model=cv2.CascadeClassifier("haarcascade_eye_tree_eyeglasses.xml")
face_model=cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

while(True):
    change_res(user32.GetSystemMetrics(0), user32.GetSystemMetrics(1))
    ret, photo =x.read()
    coord=face_model.detectMultiScale(photo)
    if(len(coord) !=0):
        w,h,_= photo.shape
        if coord[0][2]>.5*w:
            engine.say("Move away from the screen!!")
            engine.runAndWait()
            warn = messagebox.showwarning('TOO CLOSE!!', 'You are too close to the screen.\n\n Please Move Away.', parent=parent)
            
        elif coord[0][2]<.2*w:
            coord=eye_model.detectMultiScale(photo)
            if(len(coord) !=0):
                w,h,_= photo.shape
                if coord[0][2]>.1*w:
                    engine.say("Move away from the screen!!")
                    engine.runAndWait()
                    warn = messagebox.showwarning('TOO CLOSE!!', 'You are too close to the screen.\n\n Please Move Away.', parent=parent)
                    
                    
x.release()