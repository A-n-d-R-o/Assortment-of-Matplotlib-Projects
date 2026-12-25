from .matrix import Matrix

class ERO:
    """
    Elementary row operations class. Can perform any elementary row operation,
    as well as LU decomposition and RREF conversion. Though it only works 'well'
    for some ideal matrices -- it lacks proper error handling.
    """

    @staticmethod
    def id(n):
        """Return n x n identity matrix (list of lists)."""
        return [
            [1 if i == j else 0 for j in range(n)] 
            for i in range(n)
        ]
    
    @staticmethod
    def elem_mat(scalar, i, j, dim):
        """Build elementary matrix."""
        emat = ERO.id(dim)
        emat[i][j] = scalar
        return Matrix(emat)

    @staticmethod
    def scale(mat: Matrix, scalar, row, apply=True):
        """Multiply a given row by scalar value."""
        emat = ERO.elem_mat(scalar, row, row, mat.m)
        return emat @ mat if apply else emat

    @staticmethod
    def add(mat: Matrix, scalar, control, target, apply=True):
        """Add a scalar multiple from control row to target row."""
        emat = ERO.elem_mat(scalar, target, control, mat.m)
        return emat @ mat if apply else emat

    @staticmethod
    def exchange(mat: Matrix, control, target, apply=True):
        """Exchange two rows."""
        emat = ERO.id(mat.m)
        emat[control], emat[target] = emat[target], emat[control]
        return Matrix(emat) @ mat if apply else Matrix(emat)

    @staticmethod
    def LU(mat: Matrix):
        """Perform LU decomposition."""

        # initialise inverse L matrix
        L_inv = Matrix(ERO.id(mat.m))

        # loop through each column
        for j in range(mat.m):

            # select pivot value
            pivot = mat.matrix[j][j]

            # loop through entries below pivot
            for i in range(j+1, mat.m):

                entry = mat.matrix[i][j]

                # eliminate below-pivot entry
                emat = ERO.add(mat, -entry/pivot, j, i, False)
                L_inv = emat @ L_inv
                mat = emat @ mat

        return L_inv.inv(), mat

    @staticmethod
    def RREF(mat):
        """Convert to RREF."""

        # convert to upper triangular form first
        _, mat = ERO.LU(mat)

        # loop through each pivot column backwards
        for j in range(mat.m-1, -1, -1):

            # select pivot value
            pivot = mat.matrix[j][j]

            # skip if pivot is zero
            if pivot == 0: continue

            # multiple pivot to one
            mat = ERO.scale(mat, 1/pivot, j, True)

            # loop through each entries above pivot
            for i in range(j):

                entry = mat.matrix[i][j]
                
                # eliminate above-pivot entry
                mat = ERO.add(mat, -entry, j, i, True)

        return mat