# -*- coding: utf-8 -*-
"""
Created on Fri Apr  7 14:58:17 2023

@author: pau_locale
"""

import numpy as np
import cv2
import os

vid_dir = r'D:\SYDE675\Project\Train_data\aicity2023_track5\videos'
save_dir = r'D:\SYDE675\Project\data\Train\images'

frame_count = 1 

for vid_count in range(1, 101):
    os.chdir(vid_dir)
    cap = cv2.VideoCapture(f"{vid_count:03}" + ".mp4")
    
    print("Read in video ", vid_count)
    
    video_fps = cap.get(cv2.CAP_PROP_FPS),
    total_frames = cap.get(cv2.CAP_PROP_FRAME_COUNT)
    height = cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
    width = cap.get(cv2.CAP_PROP_FRAME_WIDTH)
    
    print(f"Frame Per second: {video_fps } \nTotal Frames: {total_frames} \n Height: {height} \nWidth: {width}")
    
    os.chdir(save_dir)
    
    while True:
        frame_read, image = cap.read()
        if not frame_read: 
            frame_count -= 1 #set frame_count to value it was at last image
            os.remove(str(f"{vid_count:03}" + "_" + f"{frame_count:03}" + '.jpg'))  #labels seem to be 1 less frame than in video, so delete last image
            print("Finished parsing video after", frame_count, "frames.")
            frame_count = 1
            break #when out of frames, frame_count returns False
        
        filename = str(f"{vid_count:03}" + "_" + f"{frame_count:03}" + '.jpg')
        cv2.imwrite(filename, image)
           
        frame_count+=1

