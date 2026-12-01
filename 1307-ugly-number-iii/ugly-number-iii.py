class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def lcm(x,y):
            return x*y//gcd(x,y)
        ab=lcm(a,b)
        bc=lcm(b,c)
        ca=lcm(c,a)
        abc=lcm(ab,c)
        def count(x):
            return(x//a+x//b+x//c-x//ab-x//bc-x//ca+x//abc)

        lo=1
        hi=n*min(a,b,c)
        while lo < hi:
            mid=(lo+hi)//2
            if count(mid) >= n:
                hi=mid
            else:
                lo=mid+1
        return lo