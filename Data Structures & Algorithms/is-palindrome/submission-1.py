class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        print(s)
        sdata = list(s)

        for i in range(len(sdata)):
            if((ord(s[i]) <=122 and ord(s[i]) >=97) or (ord(s[i]) <= 57 and ord(s[i])  >=48)):
                continue
            sdata[i] = '#'

        sdata = "".join(sdata)

        sdata = sdata.replace(" ","")
        sdata = sdata.replace("#","")
        print(sdata)
        
         
        for i in range(len(sdata)):
            fp = sdata[i]
            lp = sdata[len(sdata) - i - 1]

            print(fp)
            print(lp)
            print(" ")

            if(fp != lp):
                return False
        
        return True
