import torch
from torch.utils.data import DataLoader, random_split
from dataset import CrowdDataset
from model import CrowdCounter
import torch.nn as nn
import torch.optim as optim
import numpy as np

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# Load full dataset
images = np.load("images.npy")
labels = np.load("labels.npy")

full_dataset = CrowdDataset(images, labels)

# Split 80% train, 20% validation
train_size = int(0.8 * len(full_dataset))
val_size = len(full_dataset) - train_size

train_dataset, val_dataset = random_split(full_dataset, [train_size, val_size])

train_loader = DataLoader(train_dataset, batch_size=16, shuffle=True)
val_loader = DataLoader(val_dataset, batch_size=16)

model = CrowdCounter().to(device)

criterion = nn.MSELoss()
optimizer = optim.Adam(model.parameters(), lr=0.0001)

epochs = 15

for epoch in range(epochs):

    # ---- TRAIN ----
    model.train()
    train_loss = 0

    for images, labels in train_loader:
        images = images.to(device)
        labels = labels.to(device).unsqueeze(1)

        outputs = model(images)
        loss = criterion(outputs, labels)

        optimizer.zero_grad()
        loss.backward()
        optimizer.step()

        train_loss += loss.item()

    # ---- VALIDATION ----
    model.eval()
    val_mae = 0

    with torch.no_grad():
        for images, labels in val_loader:
            images = images.to(device)
            labels = labels.to(device).unsqueeze(1)

            outputs = model(images)
            val_mae += torch.mean(torch.abs(outputs - labels)).item()

    print(f"Epoch {epoch+1}")
    print(f"Train Loss: {train_loss:.2f}")
    print(f"Validation MAE: {val_mae:.2f}")
    print("------------")

torch.save(model.state_dict(), "crowd_model_improved.pth")
print("Improved Model Saved!")