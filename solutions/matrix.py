class Matrix:
    def __init__(self, data: list[list]):
        if not data or not data[0]:
            raise ValueError("Matrix data cannot be empty")
        cols = len(data[0])
        for row in data:
            if len(row) != cols:
                raise ValueError("All rows must have the same number of columns")
        self._data = [row[:] for row in data]

    @property
    def rows(self) -> int:
        return len(self._data)

    @property
    def cols(self) -> int:
        return len(self._data[0])

    def add(self, other: 'Matrix') -> 'Matrix':
        if self.rows != other.rows or self.cols != other.cols:
            raise ValueError("Matrices must have the same dimensions for addition")
        result = [
            [self._data[i][j] + other._data[i][j] for j in range(self.cols)]
            for i in range(self.rows)
        ]
        return Matrix(result)

    def multiply(self, other: 'Matrix') -> 'Matrix':
        if self.cols != other.rows:
            raise ValueError("Incompatible dimensions for multiplication")
        result = [
            [
                sum(self._data[i][k] * other._data[k][j] for k in range(self.cols))
                for j in range(other.cols)
            ]
            for i in range(self.rows)
        ]
        return Matrix(result)

    def transpose(self) -> 'Matrix':
        result = [
            [self._data[i][j] for i in range(self.rows)]
            for j in range(self.cols)
        ]
        return Matrix(result)

    def __repr__(self) -> str:
        rows = [" ".join(str(v) for v in row) for row in self._data]
        return "\n".join(rows)

    def __eq__(self, other: 'Matrix') -> bool:
        if not isinstance(other, Matrix):
            return False
        return self._data == other._data
