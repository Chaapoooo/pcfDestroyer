import torch
import torch.nn as nn

class CounterNet(nn.Module):
    def __init__(self):
        super().__init__()
        self.hidden = nn.Linear(3, 3)
        self.output = nn.Linear(3, 3)

    def forward(self, x):
        x = torch.relu(self.hidden(x))
        return self.output(x)