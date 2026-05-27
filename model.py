import torch.nn as nn
import torchvision.models as models
from torchvision.models import ResNet18_Weights

class CrowdCounter(nn.Module):
    def __init__(self):
        super(CrowdCounter, self).__init__()

        self.model = models.resnet18(weights=ResNet18_Weights.DEFAULT)

        self.model.fc = nn.Sequential(
            nn.Linear(self.model.fc.in_features, 128),
            nn.ReLU(),
            nn.Linear(128, 1)
        )

    def forward(self, x):
        return self.model(x)