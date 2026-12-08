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
