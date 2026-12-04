class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        days =[0] * len(temperatures)

        for i, temp in  enumerate(temperatures):
            while stack and temperatures[stack[-1]] < temp:
                j = stack.pop()
                days[j] =i - j

            stack.append(i)

        return days