import torch
import pandas

model = torch.hub.load('ultralytics/yolov5', 'custom', r'D:\SYDE675\Project\Models\syde_yolo_model_medium_fullrun30epoch_4_12\weights\best.pt')  # custom trained model

results = model(r'D:\SYDE675\Project\datasets\train\images\001_001.jpg')

results.xyxy[0]
print(results.pandas().xyxy[0])

print('done')
