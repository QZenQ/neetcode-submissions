class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        fp = 0
        maxf = 0
        counter = {}
        lp = 0

        for i in range(len(s)):
            counter[s[i]] = counter.get(s[i], 0) + 1

            maxf = max(maxf, counter[s[i]])            
            if((i - fp + 1 - maxf) > k):
                
                fp +=1
                counter[s[fp - 1]] -= 1
            
       
        return len(s) -1 - fp + 1