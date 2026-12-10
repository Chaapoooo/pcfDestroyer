import torch
import torch.nn as nn

class PCFDestroyer(nn.Module):
    def __init__(self):
        super().__init__()
        self.embedding = nn.Embedding(3, 16) # 3 coups possibles de 16 valeurs
        self.gru = nn.GRU(16, 32, batch_first=True) # Analyse la séquence
        self.output = nn.Linear(32, 3) # Produit 3 scores

    def forward(self, history):
        x = self.embedding(history)
        _, hidden = self.gru(x)
        logits = self.output(hidden[-1])
        return logits

model = PCFDestroyer()

history = torch.tensor([0, 1, 1, 2, 0, 2, 1, 0, 0, 1, 2, 2, 1, 0, 1, 2, 0, 1, 1, 2])

logits = model(history)

probabilities = torch.softmax(logits, dim=-1) # convertit les scores en probas

print("Scores: ", logits) # Un tensor de forme [1, 3]
print("Probabilities: ", probabilities) # 3 valeurs entre 0 et 1
print("Somme: ", probabilities.sum().item()) # somme qui doit donner environ 1