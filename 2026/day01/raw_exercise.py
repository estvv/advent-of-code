file = open("input.txt")

content = file.read()

ids = [int(id) for id in content.split('\n')]

dico = {}

for id in ids:
    if id not in dico.keys():
        dico[id] = ids.count(id)

dico = {k: v for k, v in sorted(dico.items(), key=lambda item: item[1], reverse=True)}

biggers = [list(dico)[0], list(dico)[1], list(dico)[2]]

print(biggers[0] * biggers[1] * biggers[2]) # First part - IDs that appear most often

dico = {k: v for k, v in sorted(dico.items(), key=lambda item: item[1])}

smallers = [list(dico)[0], list(dico)[1], list(dico)[2]]

print(smallers[0] * smallers[1] * smallers[2]) # Second part - IDs that appear least often

