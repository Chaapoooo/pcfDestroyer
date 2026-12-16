import torch
import torch.nn as nn
import torch.optim as optim

import data.torchnn.file as file
import data.values.values as values

x = values.x
y = values.y

# Initialisation !
counterNet = file.CounterNet() # créé une nouvelle instance de réseau de neuronne
counterNet.load_state_dict( # load un réseau de neuronne déja present et créé
    torch.load("models/counterNet.pth", weights_only=True)
)

criterion = nn.CrossEntropyLoss() # definit la fonction de perte, elle mesure l'écart en les prédicitons et le resultat attendu
optimizer = optim.Adam(
    counterNet.parameters(), # Indique à l'optimiseur quels paramètres du réseau il doit ajuster.
    lr=0.01 # Def le learning rate, la vitesse a laquell les params sont ajustés.
)

# Entrainement !
def train():
    counter = 0
    results = torch.tensor([-1, -1, -1])  # on le def a une valeur différente de y et comme ça la boucle while peut commencer
    while not torch.equal(results, y):
        counter += 1
        prediction = counterNet(x) # pas besoin de faire .forward, il est fait automatiquement avec cet appel sans (convention pytorch)
                                           # effectue une propagation avant, réseau reçoit x et effectue ses prédictions.
        loss = criterion(prediction, y) # calcule la loss en comparant predicitons et résultat attendu
                                        # plus c'est bas, plus c'est proche du res attendu.

        optimizer.zero_grad() # remet les gradients à zero avant le calcul suivant
        loss.backward() # effectue la retropropagation et calcul les gradient de la loss par rapport aux param du réseau
        optimizer.step() # demande a l'optimizer adam d'utiliser les gradients calc pour ajuster les poids et les biais du réseau

        if(counter) % 50 == 0: # tous les 50 epochs affiche la progression de l'entrainement
            print(f"Epoch {counter} | Loss : {loss.item():.6f}")
                                                # .item() recup la valeur numerique de la loss sous forme de nombre
                                                # :.6f pour 6 chiffres après la virgule

        with torch.no_grad():  # desactive le calcul des gradients dans ce bloc
                               # on le fait psk ici on ne cherche pas a entrainer le réseau
            prediction = counterNet(x)  # demande au réseau de faire des nouvelles prédiction avec les données x
            results = prediction.argmax(dim=1)  # recupere pour chaque entrée, l'indice de la classe ayant le score le + élevé
                                                    # dim=1 c'est pour cherche le max parmis les 3 classes de prediction
    return (counterNet.state_dict(), results)

