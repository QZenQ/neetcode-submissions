class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        s = 0
        a = len(matrix) 
        b = len(matrix[0]) 
        e =  a*b
        
        while e >= s:
            middle =  (s + e)//2
            if (middle >= a*b): break
            print((middle//len(matrix[0])))
            print(middle%len(matrix[0]))
            print()
            midVal = matrix[(middle//len(matrix[0]))][middle%len(matrix[0])]

            if midVal == target :
                return True
            elif target > midVal :
                s = middle + 1
            else: 
                e = middle - 1

        return False