import math

class Vector:
    """
    Column vector class. Can find norm of vectors; normalise vectors; vector
    addition and subtraction; scalar and cross products; and angle between two
    vectors.
    """

    def __init__(self, entries, dtype=float):
        """Initialise with list of values and data type."""

        # only allow for float or complex data types
        self.dtype = dtype
        if self.dtype not in (float, complex):
            raise ValueError("dtype must be `float` or `complex`.")

        # try to initialise vector with input list and type conversion
        try:
            self.vector = [self.dtype(entry) for entry in entries]
        except:
            raise ValueError(
                f"Could not convert input list entry to type "
                f"`{self.dtype.__name__}`."
            )
            
    """UNARY DUNDER METHODS"""
    
    def __getitem__(self, key):
        return self.vector[key]

    def __setitem__(self, key, value):
        self.vector[key] = self.dtype(value)

    def __str__(self):
        """Display vector with clean formatting."""

        # single value case
        if len(self.vector) == 1:
            return f"[{self.vector[0]}]"

        # multi-line bracket codes
        tl = "\u23a1"
        ml = "\u23a2"
        bl = "\u23a3"
        tr = "\u23a4"
        mr = "\u23a5"
        br = "\u23a6"

        # calculate width of vector
        width = max([len(str(entry)) for entry in self.vector])

        # build output string
        string = f"{tl}{self.vector[0]:<{width}}{tr}\n"
        for entry in self.vector[1:-1]:
            string += f"{ml}{entry:<{width}}{mr}\n"
        string += f"{bl}{self.vector[-1]:<{width}}{br}\n"
        return string

    def __eq__(self, other):
        """MAY NOT BE USEFUL."""

        if len(self.vector) != len(other.vector):
            return False
        return all([abs(ui - vi) < 1e-5 for ui, vi in zip(self, other)])

    """UNARY OPERATIONS"""

    def norm(self):
        """Return L2 norm of vector."""

        if self.dtype == float:
            return sum([entry**2 for entry in self.vector])**0.5

        if self.dtype == complex:
            return (sum(
                [entry*entry.conjugate() for entry in self.vector]
            )**0.5).real
        
    def normalise(self):
        """Normalise vector."""
        
        norm = self.norm()
        self.vector = [entry / norm for entry in self.vector]

    def copy(self):
        """Make a copy of current vector."""
        return Vector(self.vector, self.dtype)

    """BINARY DUNDER METHODS"""

    def __add__(self, other):
        """Add two vectors together."""

        # return error if vectors have different dimensions
        self.agrees_with(other)

        dtype = self.output_type(other)

        return Vector(
            [ui + vi for ui, vi in zip(self.vector, other.vector)], dtype
        )

    def __sub__(self, other):
        """Subtract two vectors."""

                # return error if vectors have different dimensions
        self.agrees_with(other)

        dtype = self.output_type(other)

        return Vector(
            [ui - vi for ui, vi in zip(self.vector, other.vector)], dtype
        )

    def __mod__(self, other):
        """`%` performs scalar product."""

        # return error if vectors have different dimensions
        self.agrees_with(other)

        if self.dtype == float:
            return sum([ui * vi for ui, vi in zip(self.vector, other.vector)])

        if self.dtype == complex:
                return sum([
                    ui * vi.conjugate() 
                    for ui, vi in zip(self.vector, other.vector)
                ])

    def __mul__(self, other):
        """
        `*` performs cross product. May not be suitable for complex-valued 
        vectors.
        """

        # return error if vectors have different dimensions
        self.agrees_with(other)

        # only define cross product for 3 dimensions
        if len(self.vector) != 3:
            raise ValueError(
                "Cross product only defined for 3-dimensional vectors."
            )

        dtype = self.output_type(other)
            
        u1, u2, u3 = self.vector
        v1, v2, v3 = other.vector
        
        return Vector(
            [u2*v3 - u3*v2, u3*v1 - u1*v3, u1*v2 - u2*v1], dtype
        )

    """BINARY OPERATIONS"""

    def angle_between(self, other):
        """Find angle (rad) between two vectors."""
        
        dot   = self % other
        u_mag = self.norm()
        v_mag = other.norm()

        return math.acos(dot / (u_mag * v_mag))

    """HELPER METHODS"""

    def output_type(self, other):
        """Returns `complex` if either vector is complex valued."""

        return complex if (
            self.dtype == complex or other.dtype == complex
        ) else float
        
    def agrees_with(self, other):
        """Determine if two vectors have the same dimension."""

        if len(self.vector) != len(other.vector):
            raise ValueError(
                "Cannot perform binary operation. "
                "Vectors have different dimensions."
            )