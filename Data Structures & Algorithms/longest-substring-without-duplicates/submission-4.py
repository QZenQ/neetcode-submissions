class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        tracker = set()

        lp = 0
        rp = 0
        count = 0
        
        
        for i in range(len(s)):

            if(s[i] in tracker):
                while lp < rp:
                    if(s[lp] == s[i]):
                        lp +=1
                        #print(lp)
                        break
                    else:
                        tracker.remove(s[lp])
                        lp +=1
                    

            else:                
                tracker.add(s[i])
            rp +=1
            count = max(rp-lp, count)

             

        return count

