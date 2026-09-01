# -*- coding: utf-8 -*-
"""
Created on Fri Apr 14 10:07:41 2023

@author: pau_locale
"""

import pandas as pd
import os
import fileinput

'''
algo:
iterate over one file at a time, do all operations on one file
1. convert from xy center to xy top left of box
2. convert all 4 coordinates/measures to 1920(x) by 1080 (y) space
3. add column for video id and frame id (pull from file name)
4. reorder columns to submission format
5. save as individual .txt file named by video.frame (xxx.yyy) (do this because default saved is xxx.y, and sorting incorrectly)

iterate through new .txt files and append
5. append files to common results.txt file
'''

os.chdir(r'D:\SYDE675\Project\yolov5\runs\detect\syde_test_detect_recorded2\labels')
txtfiles = os.listdir()
for i in txtfiles:
    #extract video number and frame number
    video = i[0:3]
    frame = int(i[4:-4])
    
    file = pd.read_csv(i, sep=" ", names = ['class', 'x_center', 'y_center', 'width', 'height', 'conf'])
    #relocate x and y to top left of bounding box
    file.x_center -= file.width*0.5
    file.y_center -= file.height*0.5
    
    #convert to 1920x1080 space
    file.height*=1080
    file.width*=1920
    file.x_center*=1920
    file.y_center*=1080
    
    #insert video number and frame number
    file.insert(0, "video_id", video)
    file.insert(1, "frame", frame)
    
    #reorder columns for output
    file = file[['video_id', 'frame', 'x_center', 'y_center', 'width', 'height', 'class', 'conf']]
    
    #save as individual file
    filename = f"{video}" + "_" + f"{frame:03d}" + ".txt"
    save_path = r'D:\SYDE675\Project\yolov5\runs\detect\syde_test_detect_recorded2\cleaned_labels\%s' %filename
    file.to_csv(save_path, index=False, header=False)

os.chdir(r'D:\SYDE675\Project\yolov5\runs\detect\syde_test_detect_recorded2\cleaned_labels')
cleaned_labels = os.listdir()
with open(r'D:\SYDE675\Project\yolov5\runs\detect\syde_test_detect_recorded2\final_results.txt', 'w') as file:
    input_lines = fileinput.input(cleaned_labels)
    file.writelines(input_lines)

