# -*- coding: utf-8 -*-
"""
Created on Mon Apr 10 16:59:13 2023

@author: pau_locale
"""

import torch
import utils
from comet_ml import Experiment
from comet_ml.integration.pytorch import log_model

experiment = Experiment(
  api_key = "Muw8AXpMyCqjkQ0HDMpnLGVke",
  project_name = "SYDE675_Project",
  workspace="vaelra"
)


# Initialize and train your model
# model = TheModelClass()
# train(model)

# Seamlessly log your Pytorch model
log_model(experiment, model, model_name="yolov5_syde_v1")

