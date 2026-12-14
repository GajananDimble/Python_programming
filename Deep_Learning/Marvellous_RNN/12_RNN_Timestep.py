sentance = "food was not good"
# Timestep    1   2   3    4
# Token       1   2   5    3
# Embedding   
words = sentance.split()

print("Actualt Sentance is:",sentance)

for index,word in enumerate(words):
    print("Timestep :",index+1,":",word)