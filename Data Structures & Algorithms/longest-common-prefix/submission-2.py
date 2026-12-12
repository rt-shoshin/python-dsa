class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        # Find shortest word
        short_word = strs[0]
        short_len = len(strs[0])

        for item in strs:
            if len(item) < short_len:
                short_len = len(item)
                short_word =item
        print(f"word = {short_word} len = {short_len}")

        for i in range(short_len):
            search = short_word[0 : short_len-i]
            print(search)
            present = True
            for j in range(len(strs)):
                print(strs[j])
                if not strs[j].startswith(search):
                    present = False
                    break
            print(present)
            if present:
                return search 
        return ""