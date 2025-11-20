# Testing if a Sudoku is solvable

import numpy as np

field1 = np.array([
		[2,6,0,0,7,0,4,8,3],
		[3,1,0,0,0,0,0,0,9],
		[5,7,0,3,4,0,0,0,2],
		[1,0,0,0,0,0,9,0,0],
		[0,8,0,0,9,0,0,3,0],
		[0,0,7,0,0,0,0,0,5],
		[7,0,0,0,5,2,0,9,4],
		[8,0,0,0,0,0,0,5,7],
		[9,5,6,0,3,0,0,2,1]])

field2 = np.array([
		[0,0,0,0,0,1,2,3,0],
		[1,2,3,0,0,8,0,4,0],
		[8,0,4,0,0,7,6,5,0],
		[7,6,5,0,0,0,0,0,0],
		[0,0,0,0,0,0,0,0,0],
		[0,0,0,0,0,0,1,2,3],
		[0,1,2,3,0,0,8,0,4],
		[0,8,0,4,0,0,7,6,5],
		[0,7,6,5,0,0,0,0,0]])

field3 = np.array([
		[0,0,0,0,3,0,1,0,0],
		[0,0,6,0,1,9,8,0,5],
		[1,3,5,7,0,8,0,0,0],
		[0,0,1,0,4,0,0,7,0],
		[8,0,0,3,0,1,5,0,0],
		[0,0,7,0,0,6,0,0,0],
		[0,0,0,1,0,0,0,0,2],
		[7,0,0,5,8,0,3,9,0],
		[0,0,9,0,0,0,0,0,0]])

# NOT SOLVABLE
field4 = np.array([
		[0,0,0,0,3,0,1,0,0],
		[0,0,6,0,1,9,8,0,5],
		[1,3,5,7,0,8,0,0,0],
		[0,0,1,0,4,0,0,7,0],
		[8,0,0,3,0,1,5,0,0],
		[0,0,7,0,0,6,0,0,0],
		[0,0,0,1,0,8,0,0,2],
		[7,0,0,5,8,0,3,9,0],
		[0,0,9,0,0,0,0,0,0]])

def unique(arr):
    if np.unique(arr[arr != 0]).size == arr[arr != 0].size:
        return True
    else:
        return False

def valid(arr):
    for row in range(0,arr.shape[1]):
        if unique(arr[row]) == False:
            return False
        if unique(arr[:,row]) == False:
            return False
    counter = 0
    block = [[],[],[]]
    blockline = [[],[],[]]
    
    while counter < arr.shape[1]:
        for i in range(0,6,3):
            blockline[0] = arr[counter]
            blockline[1] = arr[counter+1]
            blockline[2] = arr[counter+2]

            block[0] = blockline[0][i:i+3]
            block[1] = blockline[1][i:i+3]
            block[2] = blockline[2][i:i+3]
            
            testing = np.copy(block)
            if unique(testing.flatten()) == False:
                return False

        counter += 3
    return True

print(valid(field3))
print(valid(field2))
print(valid(field1))
print(valid(field4))


#TODO: Sudoku solver