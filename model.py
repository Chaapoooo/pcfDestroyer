import torch
import data.tensors.values as values
import data.torchnn.file as file

x = values.x
y = values.y

counterNet = file.CounterNet()

print(counterNet(x))