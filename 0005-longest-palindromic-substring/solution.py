class Solution:
    def longestPalindrome(self, s: str) -> str:

        n = len(s) 
        best = ""

        for i in range(n):

            if n - i <= len(best): # if where i currently to n is less than best, we break
                break

            for j in range(n - 1, -1, -1):
                
                if j - i + 1 <= len(best):
                    break

                sub = s[i:j+1]

                if sub == sub[::-1]:
                    best = sub
                    break

        return best




        
