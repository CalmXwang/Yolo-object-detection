# YOLO Object Detection Project

## Overview
This project uses YOLOv8 to perform object detection tasks.

## Features
- Dataset preparation
- Model training
- Model evaluation
- Detection visualization

## Tech Stack
Python, YOLOv8, PyTorch, OpenCV

## Results
This project includes a sample video input (`hardhat.mp4`) and detection scripts for testing YOLO-based object detection.

Example result screenshots can be added in the `results/` folder

## What I Learned
- Training deep learning models
- Hyperparameter tuning
- Evaluating model performance

## How to Run

1. Install dependencies:

```bash
pip install ultralytics opencv-python

Train the model:
python train.py
Run detection / testing:
python test.py

## Project Structure

```text
Yolo-object-detection/
├── README.md
├── data.yaml
├── generate_yaml.py
├── train.py
├── test.py
├── hardhat.mp4
├── yolo11n.pt
└── yolov8n.pt
