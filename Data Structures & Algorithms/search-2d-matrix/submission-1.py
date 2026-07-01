class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        rows = len(matrix)
        columns = len(matrix[0])
        
        start = 0
        end = (rows*columns) - 1

        while(start<=end):
            mid = (start+end)//2
            row_n = mid//columns
            column_n = mid%columns
            if matrix[row_n][column_n] == target:
                return True
            elif matrix[row_n][column_n] > target:
                end = mid - 1
            else:
                start = mid + 1
            
        return False


        