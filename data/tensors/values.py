import torch

x = torch.tensor([ #
    [1, 0, 0], # PIERRE
    [0, 1, 0], # FEUILLE
    [0, 0, 1]  # CISEAUX
], dtype=torch.float32)


y = torch.tensor([1, 2, 0], dtype=torch.long)