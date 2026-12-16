class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x != abs(x):
            return False
        num = 0
        a = x
        
        while a:
            di = a % 10
            num = num * pow(10, 1) + di
            a = a //10
            
        if num == x :
            return True
        return False

        