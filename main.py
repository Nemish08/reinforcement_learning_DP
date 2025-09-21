'''
[
[S,a,b]
[c,d,Z]
]

'''

states = ['S','A','B','C','D','G']
gamma = 0.9


# state ->action : (new_state,reward)
p = {
    "S": {"right": ("A", 0), "down": ("C", 0)},
    "A": {"left": ("S", 0), "down": ("D", 0),"right":("B",0)},
    "B": {"left": ("A", 0), "down": ("G", 1)},
    "C": {"up":("S",0),"right":("D",0)},
    "D":{"up":("A",0),"left":("C",0),"right":("G",1)},
    "G": {}
}

V = {s : 0.0 for s in states}

for _ in range(100):

    new_v  = V.copy()
    for s in states:
        if s == 'G':
            continue
        values = []
        for a,(new_s,r) in p[s].items():
            values.append(r + gamma*V[new_s])
        new_v[s] = max(values)
    V = new_v
    print("values of state : ",_," : ",V)
    
print("Final_value : ",V)

# policy function
policy = {}
for s in states:

    if s == 'G':
        continue
    best_a,best_val = None,-1e9

    for a,(s_next,r) in p[s].items():
        val = r + gamma*V[new_s]
        if(val > best_val):
            best_val,best_a = val,a

    policy[s] = best_a

print("Optimal Policy : ",policy)