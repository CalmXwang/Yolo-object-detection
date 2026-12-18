# Construction site safety detection

This project uses YOLOv8 to detect workers, protective equipment and vehicles in construction footage. The ten labels in [data.yaml](data.yaml) include hardhats, masks, safety vests and their absence.

The repository includes [a sample video](hardhat.mp4), training and playback scripts, base model weights and the trained [hardhat checkpoint](runs_train/yolov8n_safehat/weights/best.pt). Retraining requires a separate labelled dataset.

![Two people and two hardhats detected on a sample video frame](assets/prediction.jpg)

*Frame 550 from the included video, filtered to people and hardhat classes at confidence 0.50. The viewer shows all ten classes at 0.25.*

## Review predictions on video

1. Install the Python dependencies in a virtual environment.

   ```bash
   python -m pip install ultralytics opencv-python
   ```

2. The viewer loads `runs_train/yolov8n_safehat/weights/best.pt` by default. To use a different checkpoint, edit [test.py](test.py).
3. Run the viewer from the repository root on a computer with a display.

   ```bash
   python test.py
   ```

The viewer runs on the CPU and displays detections above a confidence threshold of 0.25. It leaves the original video unchanged.

## Train a model

Update the local dataset path and validation split in [data.yaml](data.yaml). Check that the class order matches your annotations. [generate_yaml.py](generate_yaml.py) contains the dataset configuration helper.

[train.py](train.py) starts from `yolov8n.pt` and uses 640-pixel images, a batch size of 16 and up to 60 epochs. It selects GPU 0 by default. Set `device="cpu"` if needed, and replace the final `some_test_images` placeholder with a real image directory before running the script.

```bash
python train.py
```

[Training curves from the local YOLOv8n run](assets/training-curves.png)
