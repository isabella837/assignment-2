# Assignment 2 - Programming in Science

# Function 1: Lists - Removing Duplicates and Sorting
# Take a list of numbers and returns a sorted list with duplicates removed.

def remove_duplicates_and_sort(numbers):
    return sorted(list(set(numbers)))    # Remove duplicates + sort

# Function 2: Single-Dimensional Arrays - Cumulative Sum
# Returns a list where each element is the cumulative sum of all previous elements.

def cumulative_sum(arr):
    result = []    # List to store results
    total = 0      # Running total

    for num in arr:
        total += num   # Add current number
        result.append(total)   # Store cumulative value

    return result

# Function 3: Slicing - Extracting Every Nth Element
# Returns every Nth element from the list. 
# Includes a check to ensure step is valid.

def slice_every_nth(lst, step):

    if step <= 0:
        print("Step must be a positive integer")   # Check if step is invalid
        return None
    
    return lst[::step]  # Slice with step 

# Function 4: Dot product
# Takes two lists and returns their dot product.
# Includes a check to ensure both lists have same length.

def dot_product(list1, list2):

    if len(list1) != len(list2):
        print("Lists must have the same length") # Mismatch error
        return None
    
    total = 0   # Accumulator

    for i in range(len(list1)):
        total += list1[i] * list2[i]  # Multiply and add

    return total

# Function 5: Matrix Multiplication
# Multiplies two matrices and returns the result.
# Includes a check for valid matrix dimensions.

def matrix_multiplication(matrix1, matrix2):

    # Check for empty matrices
    if not matrix1 or not matrix2:
        return None
    
    # Check if multiplication is possible
    if len(matrix1[0]) != len(matrix2):
        print("Invalid matrix dimensions")
        return None
    
    result = []  # Store final matrix

    # Loop through rows of matrix1
    for i in range(len(matrix1)):
        row = []  # Create a new row

        # Loop through columns of matrix2
        for j in range(len(matrix2[0])):
            total = 0   # Reset sum

            # Multiply and sum elements
            for k in range(len(matrix2)):
                total += matrix1[i][k] * matrix2[k][j]

            row.append(total)  # Add value to row
        
        result.append(row)  # Add row to result

    return result

# Running the function

if __name__ == "__main__":

    print("\n--- FUNCTION OUTPUTS ---\n")
    
    print("remove_duplicates_and_sort:", remove_duplicates_and_sort([3, 1, 2, 3, 1]))

    print("cumulative_sum:", cumulative_sum([1, 2, 3, 4]))

    print("slice_every_nth:", slice_every_nth([1, 2, 3, 4, 5, 6], 2))

    print("dot_product:", dot_product([1, 2, 3], [4, 5, 6]))

    print("matrix_multiplication:", matrix_multiplication([[1, 2], [3, 4]], [[5, 6], [7, 8]]))

    
# Testing error handling (edge case)

    print("\n--- ERROR HANDLING TEST ---\n")

    print("Testing invalid step:", slice_every_nth([1, 2, 3], 0))
    print()

    print("Testing dot product with different lengths:", dot_product([1, 2, 3], [4, 5]))
    print()

    print("Testing invalid matrix multiplication:", matrix_multiplication([[1, 2]], [[1, 2], [3, 4], [5, 6]]))










