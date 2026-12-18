class Solution:
    def validMountainArray(self, arr: list[int]) -> bool:
        n=len(arr)
        if n<3:
            return False
        i=0
        j=n-1
        while arr[i]<arr[i+1] and i+2<n:
            i+=1
        while arr[j]<arr[j-1]:
            j-=1
        return arr[i]==arr[j] and i==j and j!=0
