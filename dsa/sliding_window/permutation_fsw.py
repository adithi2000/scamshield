from collections import Counter
def checkInclusion(s1: str, s2: str) -> bool:
        count_s1 = dict(Counter(s1))
        count_s2 = {}
        window = len(s1)
        left = 0
        for right in range(len(s2)):
            x=count_s2.get(s2[right],0)
            count_s2[s2[right]] = x+1
            if right - left + 1 == window:
                if count_s1 == count_s2:
                    return True
                count_s2[s2[left]] -= 1
                if count_s2[s2[left]] == 0:
                    del count_s2[s2[left]]
                left += 1
        return False

if __name__ == "__main__":
     print(checkInclusion(s1='ab',s2="eidbcooo"))


        









        






