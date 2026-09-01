# -*- coding: utf-8 -*-
"""
Created on Tue Apr 11 18:27:21 2023

@author: pau_locale
"""

import cv2
import os

trainfull_path = r'D:\SYDE675\Project\datasets\valid_full\images' + "\\"
train_path = r'D:\SYDE675\Project\datasets\valid\images' + "\\"

os.chdir(trainfull_path)
imgs_name = os.listdir()

os.chdir(train_path)

for i in imgs_name:
    img = cv2.imread(f"{trainfull_path}" + f"{i}")
    img_resized = cv2.resize(img, (640,640))
    cv2.imwrite(i, img_resized)
    
print("done")