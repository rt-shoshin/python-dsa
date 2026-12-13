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

        present = True
        i = -1
        while present and i < short_len-1:
            i += 1
            check = short_word[i]
            print(f"check = {check}")
            for item in strs:
                if item[i] != check:
                    present = False
                    break

        return short_word[0 : i+1] if present else short_word[0 : i]
            
