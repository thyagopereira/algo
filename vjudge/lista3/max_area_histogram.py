def largest_rectangle_area(heights):
    stack = []
    max_area = 0
    n = len(heights)
    
    heights = [0] + heights + [0]
    
    for i in range(len(heights)):
        while stack and heights[i] < heights[stack[-1]]:
            h = heights[stack.pop()]
            width = i - stack[-1] - 1
            max_area = max(max_area, h * width)
        stack.append(i)
    
    return max_area


while True:
    inp = list(map(int, input().split()))
    n = inp[0]
    heights = inp[1:]

    if n == 0:
        break
    print(largest_rectangle_area(heights))



