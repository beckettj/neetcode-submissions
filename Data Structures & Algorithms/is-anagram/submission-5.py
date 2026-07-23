class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dict1 = {}
        dict2 = {}
        for c in s:
            dict1[c]=dict1.get(c,0)+1
        for c in t:
            dict2[c]=dict2.get(c,0)+1
        for key in dict1:
            if dict1.get(key,0)!=dict2.get(key,0):
                return False
        for key in dict2:
            if dict1.get(key,0)!=dict2.get(key,0):
                return False
        return True
            