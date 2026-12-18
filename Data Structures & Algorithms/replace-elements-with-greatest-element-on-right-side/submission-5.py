class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        max_till  = -1

        for i in range(len(arr)-1, -1,-1):
            tmp = arr[i]
            arr[i] = max_till
            max_till = max(max_till,tmp)
            
        return arr
