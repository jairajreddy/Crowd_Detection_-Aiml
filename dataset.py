import torch
from torch.utils.data import Dataset
import numpy as np
import cv2

class CrowdDataset(Dataset):
    def __init__(self, images, labels):
        self.images = images
        self.labels = labels

    def __len__(self):
        return len(self.images)

    def __getitem__(self, idx):
        image = self.images[idx]
        label = self.labels[idx][0]

        image = cv2.resize(image, (224, 224))
        image = image / 255.0

        # Normalize (ResNet standard)
        mean = [0.485, 0.456, 0.406]
        std = [0.229, 0.224, 0.225]

        image = (image - mean) / std

        image = torch.tensor(image, dtype=torch.float32).permute(2, 0, 1)
        label = torch.tensor(label, dtype=torch.float32)

        return image, label