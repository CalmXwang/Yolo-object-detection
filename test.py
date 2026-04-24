from ultralytics import YOLO

model = YOLO("runs_train/yolov8n_safehat/weights/best.pt")

# Video
model.predict(
    source="hardhat.mp4",
    imgsz=640,
    conf=0.25,
    device="cpu",
    show=True,
    stream=False,
    save=False
)
