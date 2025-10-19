import torch
from torch.utils.data import Dataset, DataLoader
import time
import numpy as np

# Dummy Dataset
class RandomDataset(Dataset):
    def __init__(self, size=10000, features=1024):
        self.data = torch.randn(size, features)
    
    def __len__(self):
        return len(self.data)

    def __getitem__(self, idx):
        x = self.data[idx]
        y = torch.sum(x)
        return x, y

# Benchmark Function
def benchmark_loader(num_workers):
    dataset = RandomDataset()
    loader = DataLoader(dataset, batch_size=64, num_workers=num_workers, shuffle=True)
    start = time.time()

    for i, (x, y) in enumerate(loader):
        # Simulate light compute
        _ = (x @ x.T).mean()
    print(f"Workers={num_workers}: {time.time() - start:.2f}s")

if __name__ == "__main__":
    for num_workers in [0, 2, 4, 8]:
        benchmark_loader(num_workers)
