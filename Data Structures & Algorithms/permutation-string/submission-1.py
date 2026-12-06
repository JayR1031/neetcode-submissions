class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        if len(s1) > len(s2):
            return False 

        s1_count = [0] * 26
        window_count = [0] * 26
        
        #create window

        for i in range(len(s1)):
            s1_count[ord(s1[i]) - ord('a')] += 1
            window_count[ord(s2[i]) - ord('a')] += 1

        # slide the windo and conditional matching permutations 

        for i in range(len(s2) - len(s1)):
            if s1_count == window_count:
                return True

            window_count[ord(s2[i + len(s1)]) - ord('a')] += 1
            window_count[ord(s2[i]) - ord('a')] -= 1
        
        return window_count == s1_count 
        