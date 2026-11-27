class Solution:
    def isValid(self, s: str) -> bool:
        mapping = {
            ')' : '(',
            '}' : '{',
            ']' : '['
        }

        stack = []

        for char in s:
            
            if char in mapping:
                if not bool(stack):
                    return False

                complementary = stack.pop()

                if mapping[char] != complementary:
                    return False

                continue


            stack.append(char)

        if bool(stack):
            return False

        return True