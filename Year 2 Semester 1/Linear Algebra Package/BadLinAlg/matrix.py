import math

class Matrix:
    """
    Matrix class. Entries indexed from 0. Can perform basic matrix operations,
    such as calculating trace, transpose, determinant, and inverse. It also 
    supports simple matrix algebra.
    """

    def __init__(self, mat, dtype=float):
        """Initialise with list of rows."""

        # only allow for float or complex data types
        self.dtype = dtype
        if self.dtype not in (float, complex):
            raise ValueError("dtype must be `float` or `complex`.")
            
        self.m = len(mat)    # number of rows
        self.n = len(mat[0]) # number of columns

        # verify dimensions
        for row in mat:
            if len(row) != self.n:
                raise ValueError("Matrix has invalid dimensions.")

        # try to initialise matrix with input list and type conversion
        try:
            self.matrix = [[self.dtype(entry) for entry in row] for row in mat]
        except:
            raise ValueError(
                f"Could not convert input list entry to type "
                f"`{self.dtype.__name__}`."
            )

    """UNARY DUNDER METHODS"""

    def __getitem__(self, row, col):
        return self.matrix[row][col]

    def __setitem__(self, row, col, value):
        self.matrix[row][col] = self.dtype(value)

    def __str__(self):
        """Display matrix with rows and columns formatted correctly."""

        # single row case
        if self.m == 1:
            string = '['
            for entry in self.matrix[0][:-1]:
                string += f"{entry}  "
            string += f"{self.matrix[0][-1]}]"
            return string

        # multi-line bracket codes
        tl = "\u23a1"
        ml = "\u23a2"
        bl = "\u23a3"
        tr = "\u23a4"
        mr = "\u23a5"
        br = "\u23a6"

        # calculate maximum width required for each column (with padding)
        widths = [max(
            [len(str(self.matrix[row][col])) + 2 for row in range(self.m)]
        ) for col in range(self.n)]

        # remove padding for final column
        widths[-1] -= 2

        # build output string sequentially
        string = ""
        for i, row in enumerate(self.matrix):
            if i == 0: l, r = tl, tr
            elif i == self.m-1: l, r = bl, br
            else: l, r = ml, mr
            string += f"{l}"
            for i in range(self.n):
                string += f"{row[i]:<{widths[i]}}"
            string += f"{r}\n"
        
        return string

    def __eq__(self, other):
        """
        Matrices are equal if their dimensions agree and entries are within 1e-5
        of each other.
        """

        if self.n != other.n or self.m != other.m:
            return False

        return all([
            all([abs(mij - nij) < 1e-5 for mij, nij in zip(mi, ni)])
            for mi, ni in zip(self.matrix, other.matrix)]
        )

    """UNARY OPERATIONS"""

    def trace(self):
        """Calculate matrix trace -- sum of main diagonal."""

        # raise error if not sqaure
        if not self.is_square():
            raise ValueError("Cannot calculate trace of non-square matrix.")
            
        return sum([self.matrix[i][i] for i in range(self.m)])

    def minor(self, i, j):
        """Calculate minor of matrix -- delete row i and column j."""
        
        minor = [[mij for mij in row] for row in self.matrix]
        minor.pop(i)
        for row in minor:
            row.pop(j)

        return Matrix(minor, dtype=self.dtype)

    def det(self):
        """Calculate determinant through cofactor expansion."""

        # raise error if not sqaure
        if not self.is_square():
            raise ValueError(
                "Cannot calculate determinant of non-square matrix."
            )

        # base case
        if self.n == 1 and self.m == 1:
            return self.matrix[0][0]

        # recursive case
        det = 0
        for j in range(self.n):
            det += (-1)**j * self.matrix[0][j] * self.minor(0, j).det()
            
        return det

    def T(self):
        """Calculate matrix trasnpose -- exchange rows and columns."""

        transpose = self._zeros(self.n, self.m)
        for i in range(self.n):
            for j in range(self.m):
                transpose[i][j] = self.matrix[j][i]
        return Matrix(transpose, dtype=self.dtype)

    def inv(self):
        """Calculate matrix inverse."""

        # raise error if not sqaure
        if not self.is_square():
            raise ValueError("Cannot calculate inverse of non-square matrix.")

        det = self.det()

        # raise error if not invertible
        if det == 0:
            raise ValueError("Matrix has no inverse.")

        return (Matrix([
            [(-1)**(i+j) * self.minor(i, j).det() for j in range(self.n)]
            for i in range(self.m)
        ], self.dtype) / det).T()
        
    """BINARY DUNDER METHODS"""

    def __add__(self, other):
        """Perform matrix addition."""

        # return error if matrices have different dimensions
        self.agrees_with(other)

        dtype = self.output_type(other)
        
        return Matrix([
            [self.matrix[i][j] + other.matrix[i][j] for j in range(self.n)] 
            for i in range(self.m)
        ], dtype)

    def __sub__(self, other):
        """Perform matrix subtraction."""

        # return error if matrices have different dimensions
        self.agrees_with(other)

        dtype = self.output_type(other)
        
        return Matrix([
            [self.matrix[i][j] - other.matrix[i][j] for j in range(self.n)] 
            for i in range(self.m)
        ], dtype)

    def __matmul__(self, other):
        """`@` performs matrix multiplication."""

        # check inner dimensions agree
        if self.n != other.m:
            raise ValueError("Inner dimensions do not agree. Cannot multiply.")

        dtype = self.output_type(other)

        return Matrix([
            [
                sum(
                    [self.matrix[i][k] * other.matrix[k][j] 
                     for k in range(self.n)]
                ) 
                for j in range(other.n)
            ]
            for i in range(self.m)
        ], dtype)

    def __mul__(self, other):
        """Perform scalar multiplication."""

        # scalar multiplication
        if isinstance(other, (int, float, complex)):
            return Matrix([
                [other * self.matrix[i][j] for j in range(self.n)]
                for i in range(self.m)
            ], self.dtype)

        # raise error if not multiplying by scalar
        raise ValueError(f"Cannot multiply matrix with {type(self)}")

    def __rmul__(self, other):
        """Handles matrix * scalar."""
        return self.__mul__(other)

    def __truediv__(self, other):
        """Perform scalar division."""

        # scalar division
        if isinstance(other, (int, float, complex)):
            return Matrix([
                [self.matrix[i][j] / other for j in range(self.n)]
                for i in range(self.m)
            ], self.dtype)

        # raise error if not dividing by scalar
        raise ValueError(f"Cannot dividing matrix with {type(self)}")
    
    """HELPER METHODS"""

    def output_type(self, other):
        """Returns `complex` if either vector is complex valued."""

        return complex if (
            self.dtype == complex or other.dtype == complex
        ) else float

    def agrees_with(self, other):
        """Determine if two matrices have the same dimensions."""

        if self.m != other.m or self.n != other.n:
            raise ValueError(
                "Cannot perform binary operation. "
                "Matrices have different dimensions."
            )

    @staticmethod
    def _zeros(rows, cols):
        """return list of list of zeros with given matrix dimensions."""
        return [[0 for _ in range(cols)] for _ in range(rows)]


    def is_square(self):
        """Check if matrix is square -- number of rows = number of columns."""
        return self.m == self.n