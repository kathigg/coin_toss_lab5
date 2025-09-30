import random # generate random values

def toss():
x = random.random() # Generates values between 0 and 1
if (x > 0.5):
return 1 # 

else: 
return 0 

# Ex 2
def experimental_runs(n):
    outcomes = []
    for i in range(n):
    outcomes.append(toss())
num_heads = 0
num_tails = 0
