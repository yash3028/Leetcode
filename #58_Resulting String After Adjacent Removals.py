class Solution:
    def resultingString(self, s: str) -> str:
        # we use stack to traverse the string from left to right
        st = []
        st.append(s[0])
        for i in s[1:]:
            # if st is not empty and current index ascii value > or +1 or < 1 then its consective to prev char
            # we will pop element from stack and as the string is circular if char 'a' is followed by 'z' then we can pop it too
            if st and (
                    ord(st[-1]) == ord(i) + 1 or
                    ord(st[-1]) == ord(i) - 1 or
                    (st[-1] == 'a' and i == 'z') or
                    (st[-1] == 'z' and i == 'a')
                ):
                st.pop()
            else:
                st.append(i)
            
        return "".join(st)
ans = Solution().resultingString("abc")
print(ans)