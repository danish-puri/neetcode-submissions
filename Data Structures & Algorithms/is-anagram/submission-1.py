class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        freq_s = self.breakdown(s)
        freq_t = self.breakdown(t)

        if freq_s == freq_t: 
            return True
        return False
        
    def breakdown(self,s): 
        freq_s = {}
        for n in s: 
            if n in freq_s: #increment
                freq_s[n] += 1 
            else: #create
                freq_s[n] = 1 
        return freq_s