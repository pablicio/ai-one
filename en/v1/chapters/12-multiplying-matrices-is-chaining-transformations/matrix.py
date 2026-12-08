from similarity import dot_product


def shape(A):
    return len(A), len(A[0])


def transpose(A):
    rows, columns = shape(A)
    T = []
    for j in range(columns):
        new = []
        for i in range(rows):
            new.append(A[i][j])
        T.append(new)
    return T


def matrix_times_vector(A, x):
    result = []
    for row in A:
        result.append(dot_product(row, x))
    return result


def multiply(A, B):
    Bt = transpose(B)
    result = []
    for row in A:
        new = []
        for column in Bt:
            new.append(dot_product(row, column))
        result.append(new)
    return result
