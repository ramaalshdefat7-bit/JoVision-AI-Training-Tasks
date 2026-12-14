# Task 5 – Chess Pieces Detection Using Data Augmentation

## 1. Objective
The objective of this task is to apply Data Augmentation to the chess pieces
dataset, retrain the YOLOv5 model, and evaluate its performance.

## 2. Original Dataset
- Training images: 24
- Validation images: 5
- Test images: 5
- Classes: Pawn, Knight, Bishop, Rook, Queen, King
- Original training bounding boxes: 286

## 3. Data Augmentation
Three augmented versions were generated for each original training image.

Applied transformations:
- Horizontal Flip
- Small Rotation
- Random Brightness and Contrast
- Gaussian Blur

Final training dataset:
- Original images: 24
- Augmented images: 72
- Total training images: 96

Validation and test datasets were kept unchanged.

## 4. Model Training
- Model: YOLOv5s
- Epochs: 50
- Image Size: 640
- Batch Size: 16
- Device: NVIDIA Tesla T4
- Training dataset: 96 images

## 5. Final Test Results

| Metric | Result |
|---|---:|
| Precision | 0.981 |
| Recall | 0.492 |
| mAP@50 | 0.882 |
| mAP@50-95 | 0.616 |

Test dataset:
- Images: 5
- Instances: 57

## 6. Task 4 Reference Results

Previously recorded Task 4 metrics:
- Precision: 0.463
- Recall: 0.646
- mAP@50: 0.415
- mAP@50-95: 0.255

Note: A definitive comparison requires confirming that Task 4
was evaluated on the same test split using equivalent evaluation settings.
Task 4 also used built-in YOLOv5 augmentation during training.

## 7. Conclusion
The augmented training dataset increased from 24 to 96 images.
The Task 5 model achieved high precision and mAP values on the
five-image test set. However, recall remained lower, and some classes
were not detected successfully.

Further evaluation on a larger and more diverse test dataset is
recommended before making conclusions about generalization.

## 8. Included Files
- Training_Results: YOLOv5 training outputs and model weights.
- Test_Results: Evaluation metrics, curves, and confusion matrix.
- Augmented_Images: Generated training images.
- Augmented_Labels: Corresponding YOLO annotations.
- data_task5.yaml: Dataset configuration.
## Full Submission

The complete Task 5 submission, including the augmented dataset, trained model weights, and all training and testing outputs, is available here:

[Download Task5_Submission.zip](https://drive.google.com/file/d/1FWhJc4jNie7Yao7TApcrqxGhEbgBeeE_/view?usp=drive_link)
