class Solution:
    def defangIPaddr(self, address: str) -> str:
        ans =""
        for ch in address:
            if ch ==".":
                ans =ans + "[.]"
            else:
                ans =ans+ch
        return ans
