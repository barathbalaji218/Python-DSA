class Solution():
    def isBadVersion(self, version):
        bad  = 2
        return True if version >= bad else False

    def firstBadVersion(self, n):
        l = 1
        r = n
        while l < r:
            mid = l + ((r-l)//2)
            if not self.isBadVersion(mid):
                l = mid+1
            else:
                r = mid

        return r   
            

n = 3
obj = Solution()
res = obj.firstBadVersion(n)
print(res)
