# -*- coding: utf-8 -*-
"""
Created on Fri Apr  7 22:08:41 2023

@author: pau_locale
"""

import pandas as pd
import numpy as np
import os

labels = pd.read_csv(r'D:\SYDE675\Project\Train_data\aicity2023_track5\labels.txt', header = None)
raw_data = pd.read_csv(r'D:\SYDE675\Project\Train_data\aicity2023_track5\gt.txt', 
                       names = ['video', 'frame', 'track_id', 'x_center', 'y_center', 'width', 'height', 'class'])

data = raw_data.drop(raw_data.columns[2], axis=1) #remove track_id

#format to: <video> <frame> <x_center> <y_center> <width> <height> <label>

data.x_center = data.x_center + data.width*0.5
data.y_center = data.y_center + data.height*0.5

#normalize X and Y to 0 -> 1
data.x_center /= 1920
data.y_center /= 1080
data.width /= 1920
data.height /= 1080

#organize into yolo format, video and frame value used to name .txt files
data = data[['video', 'frame', 'class', 'x_center', 'y_center', 'width', 'height']] 

#Separate out boxes into individual frames, if no bounding boxes present do not make a txt file
#format each file to <class> <x_center> <y_center> <width> <height>
os.chdir(r'D:\SYDE675\Project\data\Train\labels')
for i in range(len(data)):
    filename = f"{data.video[i]:03}" + "_" + f"{data.frame[i]:03}" + ".txt"
    data_write = data[(data['video']==data.video[i]) & (data['frame']==data.frame[i])]  #pull rows for current txt file
    data_write = data_write.iloc[:, 2:]  #isolate data we write for yolo format
    with open(filename, 'w') as f:
        f.write(data_write.to_string(header=False, index=False))
    f.close()
    #handle i iterate to address multiple boundings being included in one text file
    i += len(data_write) - 1  #add to i to skip over frames with >1 box        

'''
filename = f"{data.video[49]:03}" + "_" + f"{data.frame[49]:03}" + ".txt"
data_write = data[(data['video']==data.video[49]) & (data['frame']==data.frame[49])]  #pull rows for current txt file
data_write = data_write.iloc[:, 2:]  #isolate data we write for yolo format

with open(filename, 'w') as f:
    f.write(data_write.to_string(header=False, index=False))
f.close()'''