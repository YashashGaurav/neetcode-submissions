class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        s_char_dictionary = {}
        for s_char in s:
            if s_char not in s_char_dictionary.keys():
                s_char_dictionary[s_char] = 1
            else:
                s_char_dictionary[s_char] += 1

        t_char_dictionary = {}
        for t_char in t:
            if t_char not in t_char_dictionary.keys():
                t_char_dictionary[t_char] = 1
            else:
                t_char_dictionary[t_char] += 1     


        return dict(sorted(s_char_dictionary.items())) == dict(sorted(t_char_dictionary.items()))