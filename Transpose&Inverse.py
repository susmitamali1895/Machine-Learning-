import numpy as np
# Example matrix
A = np.array([[4,7],[2,6]])
# Transpose
transpose_A = np.transpose(A)

# Inverse (only if determinant !=0(non equals to zero means not applucable for single number))
if np.linalg.det(A)!=0:
    inverse_A = np.linalg.inv(A)
else:
    inverse_A = None
    print("Matrix has no inverse determinanent is zero")

#Display results
print("Original Matrix:\n", A)
print("\nTranspose:\n", transpose_A)
if inverse_A is not None:
    print("\nInerse :\n", inverse_A)
    