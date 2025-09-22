class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) <= 0:
            return False
        st = []
        pair = {
            ")": "(",
            "}": "{",
            "]": "[",
        }
        if s[0] in [")", "}", "]"]:
            return False
        if s[-1] in ["(", "{", "["]:
            return False

        for x in s:
            st.append(x)
            if len(st) >= 2 and st[-2] == pair.get(st[-1], None):
                st.pop()
                st.pop()

        if len(st) == 0:
            return True
        return False
