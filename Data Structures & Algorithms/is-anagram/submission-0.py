class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Check if lengths are different upfront
        if len(s) != len(t):
            return False
            
        # Create a frequency array of size 26 (initialized to 0)
        count = [0] * 26
        
        # Count frequencies in string s
        # ord() gets the ASCII value of the character
        for char in s:
            count[ord(char) - ord('a')] += 1
            
        # Decrement frequencies using string t
        for char in t:
            index = ord(char) - ord('a')
            if count[index] == 0:
                return False
            count[index] -= 1
            
        return True
