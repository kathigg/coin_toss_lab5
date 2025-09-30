import random # generate random values

def toss():
    x = random.random() # Generates values between 0 and 1
    if (x > 0.5):
        return 1 # 
    else: 
        return 0 
    
# Exercise 3
import matplotlib.pyplot as plt

def graph_coints(n):
    experiment = experimental_runs(n)
    plt.bar(['h'], ['t'], experiment)
    plt.title("Coin Toss Experiment")
    plt.xlabel("Relative Frequency")
    plt.ylabel("Outcome")

graph_coins(10) 

graph_coints(1000)

graph_coints(10000)


# Ex 2
def experimental_runs(n):
    outcomes = []
    for i in range(n):
        outcomes.append(toss())
    num_heads = 0
    num_tails = 0
    for i in range (n):
        if (outcomes[i] == 1):
            num_heads +=1
        else:
            num_tails += 1
    return num_heads/n, num_tails/n

