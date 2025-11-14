states = {
    (0, 0),
    (1, 0),
    (2, 0),
    (0, 1),
    (1, 1),
    (2, 1),
    (0, 2),
    (1, 2),
    (2, 2),
    (0, 3),
    (1, 3),
    (2, 3),
}

rewards = {
    (1, 1): -10,
    (2, 1): -20,
    (1, 2): 10,
    (2, 3): 20,
    (0, 0): 0,
    (1, 0): 0,
    (2, 0): 0,
    (0, 1): 0,
    (0, 2): 0,
    (0, 3): 0,
    (1, 3): 0,
    (2, 2): 0,
}

terminal_states = {(1, 1), (1, 2), (2, 1), (2, 3)}
actions = ["U", "L", "D", "R"]
Actions = [(0, 1), (-1, 0), (0, -1), (1, 0)]


Max_Iterations = 2000

def display_policy(policy):
    w = 3
    h = 4
    str = "" 
    for y in range(h-1,-1,-1):
        for x in [j for j in range(w)]:
            if (x,y) in terminal_states:
                str += "#"
                continue
            
            a = policy.get((x,y))
            if(a == None):
                str += "."
                continue
            str += a
        if y != 0:
            str += "\n"
    print(str)
    
    
def apply(s, a):
    new_state = None
    if a == "U":
        new_state = (s[0] + Actions[0][0], s[1] + Actions[0][1])
    if a == "L":
        new_state = (s[0] + Actions[1][0], s[1] + Actions[1][1])
    if a == "D":
        new_state = (s[0] + Actions[2][0], s[1] + Actions[2][1])
    if a == "R":
        new_state = (s[0] + Actions[3][0], s[1] + Actions[3][1])
    if new_state not in states:
        return s
    return new_state
    

def run(gamma:float):
    print("Gamma: ", gamma)
    
    Q = {}
    for s in states:
        Q[s] = [0]*len(actions)
        
    step = 0
    for k in range(Max_Iterations):
        step = k
        change = False
        for s in states:
            if s in terminal_states: continue
            for i, a in enumerate(actions):
                s1 = apply(s, a)
                max_q = max(Q[s1])
                q = rewards[s1] + gamma * max_q
                if q != Q[s][i]: Q[s][i]=q; change = True
        if not change: break

    
    
    # Generate policy:
    policy = {}
    for s in states:
        if s in terminal_states: continue
        policy[s] = None
    for s in states:
        if s in terminal_states: continue
        best_q, best_action = float('-inf'), None
        for i, a in enumerate(actions):
            if Q[s][i] > best_q: best_q = Q[s][i]; best_action = a
        if best_action != policy[s]: policy[s] = best_action
        
    print('fin at', step)
    print("Q:", Q)
    # print("Policy:", policy)
    display_policy(policy)
    
    
run(0.9)
run(0.5)
run(0.1)