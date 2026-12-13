class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        map = defaultdict(list)

        for item in strs:
            sorted_str = tuple(sorted(item, key=str.lower))
            # print(sorted_str)
            map[sorted_str].append(item)

        # print(list(map))
        return list(map.values())
        