class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        length = len(strs[0])
        
        for i in range(length):
            search = strs[0][0 : length-i]
            print(search)
            present = True
            for j in range(1, len(strs)):
                print(strs[j])
                if not strs[j].startswith(search):
                    present = False
                    break
            print(present)
            if present:
                return search 
        return ""