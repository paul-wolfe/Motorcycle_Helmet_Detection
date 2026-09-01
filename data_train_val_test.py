# -*- coding: utf-8 -*-
"""
Created on Mon Apr 10 13:41:21 2023

@author: ##########
"""

import os
import numpy as np
import shutil

#split into 80-10-10
#19864 starting images

fulldata_images = '###########\Train\images'
fulldata_labels = '###########\Train\labels'

dirs = os.listdir(fulldata_images)

'''
logistics: less workload if we cut and paste out of train folder into 
validation or test folders. Then only moving 20% of database.
1. Create random list of indices from 1-19864 (num_images)
1.5 Use the random index to find the image file name so we can localize the 
    proper txt file.
2. take first 10% of these indices and pull image file into validation
3. for each image, simultaneously pull text file into val folder, need to 
    control for the bug when no txt file exists. Should not pull any file then
4. then take next 10% of random indices and do same for test folder
'''

np.random.shuffle(dirs)

val_files = dirs[0:1986] #10% of train, 1986 images for val and test
test_files = dirs[1986:3972]

os.chdir('##########\datasets')

for i in val_files:
    shutil.move(r'##########\train\images\%s' %i, r'###########\valid\images\%s' %i)
    
    #move matching text file to labels folder if text file exists
    txtfile = i[0:7] + '.txt'
    exists = os.path.exists(r'##########\train\labels\%s' %txtfile)
    if exists:
        shutil.move(r'###########\train\labels\%s' %txtfile, r'##############\valid\labels\%s' %txtfile)


for i in test_files:
    shutil.move(r'##############\train\images\%s' %i, r'###########\test\images\%s' %i)
    
    #move matching text file to labels folder if text file exists
    txtfile = i[0:7] + '.txt'
    exists = os.path.exists(r'###########\train\labels\%s' %txtfile)
    if exists:
        shutil.move(r'###########\train\labels\%s' %txtfile, r'############\test\labels\%s' %txtfile)
