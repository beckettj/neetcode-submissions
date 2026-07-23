from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        news = s.lower()
        newt = t.lower()
        return Counter(news)==Counter(newt)
            