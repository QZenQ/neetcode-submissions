class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:

        def calcTime(p, s):
            return ((target - p)/s)
        Q = []
        for i in range(len(position)):
            Q.append((position[i], speed[i]))
       
        Q.sort(reverse = True)      

        S = []
        for i in range(len(Q)):
            if not S:
                S.append(calcTime(Q[i][0], Q[i][1]))                
            elif(calcTime(Q[i][0], Q[i][1]) > S[-1]):
                S.append(calcTime(Q[i][0], Q[i][1]))


        

        return len(S)