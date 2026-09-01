# -*- coding: utf-8 -*-
"""
Created on Mon Apr 10 16:59:13 2023

@author: #######
"""

import torch
import utils
from comet_ml import Experiment
from comet_ml.integration.pytorch import log_model

experiment = Experiment(
  api_key = "#####",
  project_name = "##########",
  workspace="########"
)


# Initialize and train the model
model = TheModelClass()
train(model)

# Log the Pytorch model
log_model(experiment, model, model_name="yolov5_syde_v1")

