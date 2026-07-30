class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        bigtable = {}
        for i in range(len(strs)):
            bigtable[i] = {}
            for char in strs[i]:
                bigtable[i][char] = bigtable[i].get(char, 0) + 1
        arr = []
        leng = len(bigtable)
        for i in range(leng):
            if i not in bigtable:
                continue
            temp = []
            for j in range(i + 1, leng):
                if j not in bigtable:
                    continue
                if bigtable[i] == bigtable[j]:
                    temp.append(strs[j])
                    bigtable.pop(j)
            temp.append(strs[i])
            arr.append(temp)
        return arr
