import random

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


def run(gamma: float):
    print("Gamma: ", gamma)
    policy = {}
    for s in states:
        if s in terminal_states:
            continue
        policy[s] = random.choice(actions)

    V = {}
    step = 0
    for k in range(Max_Iterations):
        step = k
        for s in states:
            V[s] = 0
        for value_loop in range(Max_Iterations):
            change = False
            for s in states:
                if s in terminal_states:
                    continue
                s1 = apply(s, policy[s])
                
                v = V[s]
                V[s] = max(V[s], rewards[s1] + gamma * V[s1])
                if v != V[s]:
                    change = True
            if not change:
                break
        # print(V)

        # Improve policy:
        change = False
        for s in states:
            if s in terminal_states:
                continue
            best_v, best_a = float("-inf"), None
            for a in actions:
                s1 = apply(s, a)
                v = rewards[s1] + gamma * V[s1]
                if v > best_v:
                    best_v = v
                    best_a = a
            if best_a != policy[s]:
                policy[s] = best_a
                change = True
        # print(policy)
        if not change:
            break

    print('fin at', step)
    print("Values: ", V)
    # print("Policy: ", policy)
    display_policy(policy)


run(0.9)
run(0.5)
run(0.1)



    