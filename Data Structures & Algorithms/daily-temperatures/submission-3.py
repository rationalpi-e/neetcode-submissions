class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        days =[]

        for i, temp in  enumerate(temperatures):
            while stack and temperatures[stack[-1]] < temp:
                j = stack.pop()
                days.append(i - j)

            stack.append(i)

        return days