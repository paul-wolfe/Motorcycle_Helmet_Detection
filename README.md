# Motorcycle Helmet Detection Using YOLOv5

A computer‑vision pipeline developed for the AI City Challenge 2023 (CVPR), focused on detecting motorcycle riders and classifying helmet use from raw traffic‑camera footage.

*Disclaimer: This project was completed in 2023 for educational purposes, AI was NOT used for any portion.*

---
<img width="523" height="524" alt="image" src="https://github.com/user-attachments/assets/f28485e8-300e-4405-bd6a-43d124abc0b4" />

## Overview

The AI City Challenge provides 100 labelled traffic‑camera video clips for training models capable of detecting motorcycle riders and determining whether they are wearing helmets. Participants submit predictions on a withheld test set, with performance evaluated as the prediction accuracy across classes.

This project implements a full end‑to‑end pipeline:

- Convert raw videos and labels into YOLOv5‑compatible datasets  
- Train a specialized YOLOv5 model  
- Run inference on unseen competition videos  
- Convert predictions back into the challenge’s required submission format  

The final model achieved **~70% accuracy**, placing **5th overall** on the challenge leaderboard (unsubmitted).

---

## Key Results

- **mAP@50–95:** ~0.70  
- **Leaderboard Rank:** 5th  
- **Strengths:**  
  - High accuracy on large, centered targets  
  - Robust detection across sequences even when individual frames fail  
- **Challenges:**  
  - Small, distant targets represented by very few pixels  
  - Compression artifacts reducing detail in background regions  

Although frame‑level accuracy is imperfect, real‑world performance is likely higher because riders typically appear across many consecutive frames. During analysis, I observed the model fairly reliably detects each rider at least once during their time in view.

---

## Pipeline Summary

### 1. Data Preparation

#### Extract frames from all training videos  
**Script:** `data_organize.py`  
- Iterates through all 100 training clips  
- Saves each frame as a .jpg
- Applies consistent naming for later label matching  

#### Split master ground‑truth file into per‑frame labels  
**Script:** `ground_truth_organize.py`  
- Parses the challenge’s single label file  
- Groups bounding boxes by frame index  
- Writes one .txt label file per frame  

#### Convert bounding boxes to YOLO format  
**Script:** `ground_truth_organize.py`  
- Converts pixel coordinates to YOLO format  
- Normalizes values to [0, 1]  
- Ensures compatibility with YOLOv5 training method

#### Create 80‑10‑10 train/val/test split  
**Script:** `data_train_val_test.py`  
- Randomly assigns frames to each split  
- Moves images and labels together  
- Produces YOLOv5‑ready directory structure  

#### Downscale images to 640×640  
**Script:** `image_downscale.py`  
- Resizes all images for Colab memory constraints  
- Ensures uniform input resolution  

---

## 2. YOLOv5 Training

#### Load pretrained weights  
**Script:** YOLOv5 `train.py`  
- Uses standard YOLOv5 weights (e.g., yolov5s.pt)  
- Faster convergence on the challenge dataset  

#### Train for 30 epochs (batch size 16)  
**Script:** YOLOv5 `train.py`  
- Runs full training loop  
- Logs losses and validation metrics
- Monitored training curves to ensure a majority of performance was obtained without overfitting 

---

## 3. Inference & Submission Generation

#### Run inference on competition videos  
**Script:** YOLOv5 `detect.py`  
- Produces YOLO‑format predictions for each frame using test data

#### Convert predictions to challenge format  
**Script:** `results_consolidation.py`  
- Converts YOLO bounding boxes back to pixel coordinates  
- Restores original 1920×1080 resolution  
- Adds video/frame identifiers  
- Concatenates all predictions into a single submission file  

---

## Discussion & Reflections

A central takeaway from the YOLOv5 portion of the project was how much of the final performance depended not on the model architecture, but on the quality and structure of the dataset. Preparing the raw videos, reorganizing labels, converting bounding boxes, and building a consistent train/val/test split required many small decisions. Choices such as whether to downsample images, how to handle class indexing, or how aggressively to prune redundant frames all shaped the model’s learning dynamics. Fortunately, developing this pipeline was a generally pleasant experience getting to problem solve and optimize each step.

In hindsight, downscaling all images to 640×640 should have been done earlier. This single change dramatically reduced memory pressure, enabled training on Google Colab, and did so with minimal loss in performance (the latter of which is still fascinating to me). Similarly, the dataset contained substantial redundancy due to consecutive video frames being nearly identical. A more deliberate frame‑sampling strategy or augmentation‑based expansion would likely have produced a more efficient dataset without sacrificing representativeness.

The trained YOLOv5 model demonstrated strong practical performance: even when it failed to detect a motorcycle in every frame, it reliably detected each rider at least once during their time in view. This highlights a key distinction between frame‑level mAP and sequence‑level utility. In real deployments, temporal continuity provides a natural robustness.

One signifcant challenge was the imbalanced dataset which had proportionally scarce instances of passengers (both 1 and 2 position) wearing helmets, and similarly, very few instances of passenger 2 at all. Accordingly, this was an area the model struggled the most with given the limited training data available in the dataset. Methods such as data augmentation could help bolster the training data available, and increasing the cost for misclassifying these rarer cases could help force the model to learn them better (though with such few samples, this would likely still struggle to generalize). Additional logic could also be incorporated into the model to take advantage of the fact that in order for a passenger (2nd position) to be present, we must also find a driver and passenger (1st position) present. 

Finally, the project revealed an opportunity for future work: incorporating temporal information directly into the detection pipeline. The dataset includes track_id values linking objects across frames, and leveraging this continuity could improve consistency for small or distant targets. Although not implemented here, this direction remains promising.

---

## Future Work
- Incorporate temporal tracking (don't treat individual frames as independent events)
- Improve handling of underrepresented classes (e.g. data augmentation)
- Explore higher‑resolution models (YOLOv5‑x, YOLOv8), hardware-dependent

