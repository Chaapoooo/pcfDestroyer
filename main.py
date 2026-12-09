import json

NAME = "P1"
MOVES = ["p", "f", "c"]

def storeData():
    data = [1,2,3,4,5]
    with open("./plays.json", "w") as f:
        json.dump(data, f)


def analyse(parties: list[dict[winner: str, P1: str, P2: str]]):
    myRockCount, myPaperCount, myScissorsCount, theirRockCount, theirPaperCount, theirScissorsCount = 0, 0, 0, 0, 0, 0
    myWinningRock, myWinningPaper, myWinningScissors, myLoosingRock, myLoosingPaper, myLoosingScissors = 0, 0, 0, 0, 0, 0
    for i in range(len(parties)):
        winner, myMove, theirMove = parties[i][winner], parties[i][P1], parties[i][P2]

        # Checking and counting my AI plays
        if myMove == "p": myRockCount += 1
        elif myMove == "f": myRaperCount += 1
        elif myMove == "c": myScissorsCount += 1

        # Checking and counting their AI plays
        if theirMove == "p": theirRockCount += 1
        elif theirMove == "f": theirPaperCount += 1
        elif theirMove == "c": theirScissorsCount += 1

        # Check winner and if me, adds and gets winning move
        if winner == "P1" and myMove == "p": myWinningRock += 1
        elif winner == "P1" and myMove == "f": myWinningPaper += 1
        elif winner == "P1" and myMove == "c": myWinningScissors += 1
        elif winner == "P2" and theirMove == "p": theirRockCount += 1







def predict(parties: list[dict[winner: str, P1: str, P2: str]]):
    pass

storeData()