class Solution:
    def isNumber(self, s: str) -> bool:
        s_digit=False
        s_dot=False
        s_e=False
        d_ae=True
        for i,ch in enumerate(s):
            if ch.isdigit():
                s_digit=True
                if s_e:
                    d_ae=True
            elif ch in "+-":
                if i>0 and s[i-1] not in 'eE':
                    return False
            elif ch=='.':
                if s_dot or s_e:
                    return False
                s_dot=True
            elif ch in 'eE':
                if s_e or not s_digit:
                    return False
                s_e=True
                d_ae=False
            else:
                return False
        return s_digit and d_ae