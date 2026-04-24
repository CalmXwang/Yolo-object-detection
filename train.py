from ultralytics import YOLO

def main():
    model = YOLO("yolov8n.pt")

    model.train(
        data="data.yaml",
        epochs=60,
        imgsz=640,
        batch=16,
        # device="cpu",
        device=0,
        workers=4,
        patience=50,
        project="runs_train",
        name="yolov8n_safehat",
        exist_ok=True
    )

    model.val(data="data.yaml", imgsz=640)
    model.predict(source="some_test_images", imgsz=640, conf=0.25)

if __name__ == "__main__":
    main()
