from collections import deque

def play(skill, p1, p2, wins):

    if p1 > p2 : 
        winner = p1
        skill.append(p2)
    else : 
        winner = p2
        skill.append(p1)    
    
    if winner not in wins: wins[winner] = 1
    else: wins[winner] += 1

    return winner
    
skill = deque()
n, k = [int(i) for i in str(input()).split()]
[skill.append(int(i)) for i in str(input()).split()]

wins = {}
maxskill = max(skill)

p1 = skill.popleft()
p2 = skill.popleft()
winner = play(skill, p1, p2, wins)

while(True):
    
    if wins[winner] == k:
        print(winner)
        break
    elif winner == maxskill:
        print(maxskill)
        break
    else:  
        cp = skill.popleft()
        winner = play(skill, cp, winner, wins)