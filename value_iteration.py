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


Max_Iterations = 200000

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


def run(gamma: float):
    print("Gamma: ", gamma)

    # This is kinda broken i think
    # It updates the values into an existing array and also uses the same values
    # It overwrites the values that it's using
    # V = {}
    # for s in states:
    #     V[s] = 0

    # for k in range(Max_Iterations):
    #     change = False
    #     for s in states:
    #         if s in terminal_states:
    #             V[s] = rewards[s]
    #             continue
    #         for a in actions:
    #             s1 = apply(s, a)
    #             v = V[s]
    #             V[s] = max(V[s], rewards[s1] + gamma * V[s1])
    #             if v != V[s]:
    #                 change = True
    #     if not change:
    #         print('fin at', k)
    #         break
    
    
    V = {}
    for s in states:
        V[s] = 0
    
    step = 0
    for k in range(Max_Iterations):
        step = k
        V1 = {}
        for s in states:
            V1[s] = 0
            if s in terminal_states:
                V1[s] = rewards[s]
        
        for s in states:
            if s in terminal_states:
                continue
            for a in actions:
                s1 = apply(s, a)
                
                # Was using rewards[s1] instead of reward[s]
                V1[s] = max(V[s], rewards[s] + gamma * V[s1])
                
        change = False
        for s in states:
            if V[s] != V1[s]:
                change = True
            V[s] = V1[s]
        if not change:
            break
        


    # Generate policy:
    policy = {}
    for s in states:
        policy[s] = None
    for s in states:
        if s in terminal_states:
            continue
        best_v, best_action = float("-inf"), None
        for a in actions:
            s1 = apply(s, a)
            if s1 in terminal_states:
                v = rewards[s1]
            else:
                v = V[s1]
            if v > best_v:
                best_v = v
                best_action = a
        policy[s] = best_action
        
    print('fin at', step)
    print("Values: ", V)
    # print("Policy: ", policy)
    display_policy(policy)

run(0.9)
run(0.5)
run(0.1)

# I don't know why it thinks that bumping into the wall is better than getting the reward on the tile over
# I thought it might have had something to do with writing into actively used values, but
# the issue is still present
# Fixed
#    Was using rewards[s1] instead of reward[s]
#    V1[s] = max(V[s], rewards[s] + gamma * V[s1])
"""
RU#
L#R
U##
ULL
"""