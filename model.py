import torch
import torch.nn as nn
import torch.optim as optim

import data.torchnn.file as file
import data.values.values as values
import train as train

x = values.x
y = values.y

trained_weights, predictions = train.train()

torch.save(trained_weights , "models/counterNet.pth") # récupere les parametres appris et les save dans un fichier .pth

print("Predictions :", predictions) # affiche les classes prédites
print("Attendu :", y) # affiches les classes attendues