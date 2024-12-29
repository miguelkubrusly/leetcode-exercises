from typing import List


class Solution:
    def trap(self, height: List[int]) -> int:
        water_area = 0
        for wall1 in range(0, len(height) - 1):
            depth = height[wall1] - height[wall1 + 1]

            if depth > 0:
                for wall2 in range(wall1 + 2, len(height)):
                    if height[wall2] >= height[wall1]:
                        valley_distance = wall2 - wall1 - 1
                        water_area += depth * valley_distance
                        break
                    elif height[wall2] == max(height[wall1 + 1 :]):
                        depth = height[wall2] - height[wall1 + 1]
                        if depth > 0:
                            water_area += depth * valley_distance

        return water_area


# print("========================================================")
# print("input: [1,0,1] -> output: 1")
# print(Solution().trap([1, 0, 1]))
# print("========================================================")
# print("input: [] -> output: 0")
# print(Solution().trap([]))
# print("========================================================")
# print("input: [10,0] -> output: 0")
# print(Solution().trap([10, 0]))
# print("========================================================")
# print("input: [100,101] -> output: 0")
# print(Solution().trap([100, 101]))
print("========================================================")
print("input: [1,0,2,0,4,0,0,1] -> output: 5")
print(Solution().trap([1, 0, 2, 0, 4, 0, 0, 1]))
print("========================================================")
print("input: [0,12,11,21,12,12,12,20,1,0] -> output: 25")
print(Solution().trap([0, 12, 11, 21, 12, 12, 12, 20, 1, 0]))


# ======================================================== #
# ======================================================== #
# ======================================================== #
""" 
  42. Trapping Rain Water
  Hard
  Topics
  Companies

  Given n non-negative integers representing an elevation map where the width of each bar is 1, compute how much water it can trap after raining.



  Example 1:

  Input: height = [0,1,0,2,1,0,1,3,2,1,2,1]
  Output: 6
  Explanation: The above elevation map (black section) is represented by array [0,1,0,2,1,0,1,3,2,1,2,1]. In this case, 6 units of rain water (blue section) are being trapped.

  Example 2:

  Input: height = [4,2,0,3,2,5]
  Output: 9



  Constraints:

  n == height.length
  1 <= n <= 2 * 104
  0 <= height[i] <= 105

  """
