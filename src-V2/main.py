import random
from tokenizer import tokenize

fileDirectory = input("Which file do you want to use for training? ")


with open(fileDirectory,"r", encoding = "utf-8") as file:
    text = file.read()
    text = text.lower()

tokens = tokenize(text)

model = {}

def trainmodel(tokens, model):
    for i in range(len(tokens) - 2):
        current = tokens[i] + "|" + tokens[i + 1] 
        nextState = tokens[i + 2]

        if current not in model:
            model[current] = {}

        if nextState not in model[current]:
            model[current][nextState] = 1
        else:
            model[current][nextState] += 1
    return


def nextStateOf(state):
    # This function chooses the next state from the current state
    state_dict = model.get(state, {})
    total = sum(state_dict.values())
    if total == 0:
        return None
    r = random.randint(1, total)

    cumulative = 0

    for token, count in state_dict.items():
        cumulative += count
        if r <= cumulative:
            return token
    
    return None

def split(string, splitter, spacer):
    head, sep, tail = string.partition(splitter)
    if not sep:  # splitter not found
        return string
    return spacer.join([head, tail])

def generateText(start, additionalWords):
    currentString = start
    nextWord = nextStateOf(currentString)
    output = split(currentString, "|", " ")
    for i in range(additionalWords):
        if not nextWord: return output
        output += " " + nextWord
        first,sep,second = currentString.partition("|")
        currentString = second + "|" + nextWord
        nextWord = nextStateOf(currentString)

    return output

def chooseStartFrom(model):
    dictList = []
    for key, inner in model.items():
        for i in range(len(inner)):
            dictList.append(key)
    
    return dictList[random.randint(0, len(dictList) - 1)]

def main():
    trainmodel(tokens,model)

    while True:        
        words = int(input("How many words do you want? "))
        print(generateText(chooseStartFrom(model),words))

main()