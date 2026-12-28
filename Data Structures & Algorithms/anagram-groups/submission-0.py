class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        arr_dict = {}
        groups = List[List[str]]
        for word in strs:
            letter_count = [0] * 26
            for char in word:
                letter_count[ord(char) - ord('a')] += 1
            letterCount_key = tuple(letter_count)
            if letterCount_key in arr_dict:
                arr_dict[letterCount_key].append(word)
            else:
                arr_dict[letterCount_key] = []
                arr_dict[letterCount_key].append(word)
        return list(arr_dict.values())