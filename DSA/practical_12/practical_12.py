"""
DSA Practical 12: Sparse Matrix Representation and Operations
"""


class SparseMatrix:
    def __init__(self, rows, cols, triplets=None):
        """
        triplets is a list of (row_index, col_index, value) for non-zero entries.
        """
        self.rows = rows
        self.cols = cols
        self.triplets = sorted(triplets or [], key=lambda t: (t[0], t[1]))

    @classmethod
    def from_dense(cls, matrix):
        """Build a SparseMatrix (3-tuple representation) from a 2D list."""
        if not matrix or not matrix[0]:
            raise ValueError("Matrix cannot be empty.")
        rows = len(matrix)
        cols = len(matrix[0])
        triplets = []

        for r in range(rows):
            if len(matrix[r]) != cols:
                raise ValueError("All rows in the matrix must have equal length.")
            for c in range(cols):
                if matrix[r][c] != 0:
                    triplets.append((r, c, matrix[r][c]))

        return cls(rows, cols, triplets)

    def to_dense(self):
        """Reconstruct the 2D dense matrix from triplet representation."""
        dense = [[0 for _ in range(self.cols)] for _ in range(self.rows)]
        for r, c, val in self.triplets:
            dense[r][c] = val
        return dense

    def is_sparse(self):
        """A matrix is sparse if zero entries outnumber non-zero entries."""
        total = self.rows * self.cols
        zero_count = total - len(self.triplets)
        return zero_count > total / 2

    def transpose(self):
        """Return the transpose of the sparse matrix."""
        transposed = [(c, r, val) for r, c, val in self.triplets]
        return SparseMatrix(self.cols, self.rows, transposed)

    def add(self, other):
        """Add two sparse matrices of identical dimensions using two-pointer merge."""
        if self.rows != other.rows or self.cols != other.cols:
            raise ValueError("Matrices must have the same dimensions for addition.")

        result = []
        i, j = 0, 0
        while i < len(self.triplets) and j < len(other.triplets):
            r1, c1, v1 = self.triplets[i]
            r2, c2, v2 = other.triplets[j]

            if (r1, c1) < (r2, c2):
                result.append((r1, c1, v1))
                i += 1
            elif (r2, c2) < (r1, c1):
                result.append((r2, c2, v2))
                j += 1
            else:
                summed = v1 + v2
                if summed != 0:
                    result.append((r1, c1, summed))
                i += 1
                j += 1

        while i < len(self.triplets):
            result.append(self.triplets[i])
            i += 1
        while j < len(other.triplets):
            result.append(other.triplets[j])
            j += 1

        return SparseMatrix(self.rows, self.cols, result)

    def display_dense(self, title="Matrix"):
        print(f"\n{title} ({self.rows}x{self.cols}):")
        for row in self.to_dense():
            print("  " + "  ".join(f"{val:4}" for val in row))

    def display_triplets(self, title="Sparse Triplet Representation"):
        print(f"\n{title}:")
        print(f"Header -> Rows: {self.rows}, Cols: {self.cols}, Non-Zero: {len(self.triplets)}")
        print("Row | Col | Value")
        print("-" * 20)
        for r, c, val in self.triplets:
            print(f"{r:3} | {c:3} | {val:5}")


def read_dense_matrix():
    """Read a matrix from stdin or return a default 4x5 sparse matrix."""
    choice = input("Use sample 4x5 sparse matrix? (y/n) [y]: ").strip().lower()
    if choice != "n":
        return [
            [0, 0, 3, 0, 4],
            [0, 0, 5, 7, 0],
            [0, 0, 0, 0, 0],
            [0, 2, 6, 0, 0],
        ]

    rows = int(input("Enter number of rows: "))
    cols = int(input("Enter number of columns: "))
    if rows <= 0 or cols <= 0:
        raise ValueError("Rows and columns must be positive integers.")

    matrix = []
    print(f"Enter {rows} rows with {cols} space-separated integers each:")
    for r in range(rows):
        row = [int(x) for x in input(f"Row {r}: ").split()]
        if len(row) != cols:
            raise ValueError(f"Row {r} must contain exactly {cols} values.")
        matrix.append(row)
    return matrix


def main():
    try:
        dense_a = read_dense_matrix()
        sparse_a = SparseMatrix.from_dense(dense_a)

        sparse_a.display_dense("Original Matrix A")
        print(f"\nIs Sparse Matrix? {'Yes' if sparse_a.is_sparse() else 'No'}")
        sparse_a.display_triplets("Triplet Form of A")

        transposed_a = sparse_a.transpose()
        transposed_a.display_triplets("Transpose of A (Triplet Form)")
        transposed_a.display_dense("Transpose of A (Dense)")

        # Demonstrate Sparse Matrix Addition (A + A)
        sum_matrix = sparse_a.add(sparse_a)
        sum_matrix.display_triplets("Sparse Addition (A + A)")
    except ValueError as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
