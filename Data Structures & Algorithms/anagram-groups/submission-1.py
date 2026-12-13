class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        map = {}

        for item in strs:
            sorted_str ="".join(sorted(item, key=str.lower))
            # print(sorted_str)
            if sorted_str in map:
                map[sorted_str].append(item)
            else:
                map[sorted_str] = [item]

        # print(list(map.values()))
        return list(map.values())
        