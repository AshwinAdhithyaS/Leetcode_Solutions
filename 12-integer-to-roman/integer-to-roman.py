class Solution:
    def intToRoman(self, num: int) -> str:
        symlist = [["I", 1], ["IV", 4], ["V", 5], ["IX", 9],["X", 10], ["XL", 40], ["L", 50], ["XC", 90],["C", 100], ["CD", 400], ["D", 500], ["CM", 900],["M", 1000]]
        out=""
        for rom,val in reversed(symlist):
            if num // val:
                out+=(num//val)*rom
                num=num%val
        return out