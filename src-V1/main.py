import random
from tokenizer import tokenize

fileDirectory = input("Which file do you want to use for training? ")


with open(fileDirectory,"r", encoding = "utf-8") as file:
    text = file.read()
    text = text.lower()

tokens = tokenize(text)

model = {}

def trainmodel(tokens, model):
    for i in range(len(tokens) - 1):
        current = tokens[i]
        nextState = tokens[i + 1]

        if current not in model:
            model[current] = {}
        if nextState in model[current]:
            model[current][nextState] += 1
        else:
            model[current][nextState] = 1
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
def generateText(start, words):
    currentWord = start
    finalString = currentWord
    for i in range(words):
        nextword = nextStateOf(currentWord)
        if(nextword != None):
            finalString = finalString + " " + nextword
            currentWord = nextword

    return finalString
        
def main():
    trainmodel(tokens,model)

    while True:

        startWord = input("Enter starting word: ")
        words = int(input("How many words do you want? "))
        print(generateText(startWord,words))

main()
