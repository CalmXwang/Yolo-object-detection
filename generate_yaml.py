import os
import yaml


category_names = [
    "Hardhat",
    "Mask",
    "NO-Hardhat",
    "NO-Mask",
    "NO-Safety Vest",
    "Person",
    "Safety Cone",
    "Safety Vest",
    "machinery",
    "vehicle"
]

def get_subdir(path, name):
    d = os.path.join(path, name)
    return d if os.path.isdir(d) else None


def scan_class_ids(labels_dir):
    """
    Scan for class_ids that appear in the txt file
    """
    class_ids = set()

    if labels_dir is None or not os.path.isdir(labels_dir):
        return set()

    for file in os.listdir(labels_dir):
        if file.endswith(".txt"):
            with open(os.path.join(labels_dir, file), "r") as f:
                for line in f:
                    line = line.strip()
                    if line == "":
                        continue
                    cls_id = int(line.split()[0])
                    class_ids.add(cls_id)

    return class_ids


def generate_yolov8_yaml():
    root = os.path.abspath(os.getcwd())
    print(f"Current directory：{root}")

    # Automatically identify directory structure
    train_path = get_subdir(root, "train/images") or get_subdir(root, "images/train")
    val_path   = get_subdir(root, "val/images")   or get_subdir(root, "images/val")
    test_path  = get_subdir(root, "test/images")  or get_subdir(root, "images/test")

    label_train = get_subdir(root, "train/labels") or get_subdir(root, "labels/train")
    label_val   = get_subdir(root, "val/labels")   or get_subdir(root, "labels/val")

    # Scan for previously encountered class_id
    ids = scan_class_ids(label_train) | scan_class_ids(label_val)
    if not ids:
        print("No category ID was detected; all categories will be used by default.")
        used_names = category_names
    else:
        used_names = [category_names[i] for i in sorted(ids)]

    yaml_dict = {
        "path": root,
        "train": train_path.replace(root + os.sep, "") if train_path else "",
        "val": val_path.replace(root + os.sep, "") if val_path else "",
        "test": test_path.replace(root + os.sep, "") if test_path else "",
        "names": used_names
    }

    yaml_path = os.path.join(root, "data.yaml")

    with open(yaml_path, "w", encoding="utf-8") as f:
        yaml.dump(yaml_dict, f, allow_unicode=True)

    print("\n✔ YOLOv8 data.yaml Generated：", yaml_path)
    print("\nThe content is as follows：\n")
    print(yaml.dump(yaml_dict, allow_unicode=True))


if __name__ == "__main__":
    generate_yolov8_yaml()
