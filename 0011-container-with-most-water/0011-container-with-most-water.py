class Solution:
    def maxArea(self, height: List[int]) -> int:
        r=len(height)-1
        l=0
        max_water=0
        while l<r:
            water=min(height[l],height[r])*abs(l-r)
            if height[l]<height[r]:
                l+=1
            else:
                r-=1
            # elif height[l]>height[r]:
            #     r-=1
            # else:
            #     l+=1
            #     r-=1
            max_water=max(max_water,water)

        return max_water

