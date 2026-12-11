# Group Anagrams — LeetCode #49 (Medium)
# https://leetcode.com/problems/group-anagrams/
#
# Given a list of strings strs, group the anagrams together. Return the groups in any order.
#
# Pattern: hashing — map every word to a "signature" key; anagrams share the same key

def groupAnagrams(strs: list[str]) -> list[list[str]]:
    group_dict={}
    for str_ in strs:
        key = tuple(sorted(str_))
        get_group = group_dict.get(key)
        if get_group is None:
            group_dict[key] = [str_]
        else:
            group_dict[key].append(str_)

    return list(group_dict.values())

if __name__ == "__main__":
    print(groupAnagrams(strs=["eat","tea","tan","ate","nat","bat"]))

