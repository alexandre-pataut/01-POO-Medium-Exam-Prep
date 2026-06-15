def parse_line(line: str, delimiter: str = ',') -> list[str]:
    fields = []
    current = []
    in_quotes = False
    i = 0
    while i < len(line):
        ch = line[i]
        if ch == '"':
            if in_quotes and i + 1 < len(line) and line[i + 1] == '"':
                current.append('"')
                i += 2
                continue
            in_quotes = not in_quotes
        elif ch == delimiter and not in_quotes:
            fields.append(''.join(current))
            current = []
        else:
            current.append(ch)
        i += 1
    fields.append(''.join(current))
    return fields


class CSVReader:
    def __init__(self, filepath: str, delimiter: str = ','):
        self.filepath = filepath
        self.delimiter = delimiter

    def read(self) -> list[dict]:
        with open(self.filepath, 'r', encoding='utf-8') as f:
            lines = [line.rstrip('\n') for line in f]
        if not lines:
            return []
        headers = parse_line(lines[0], self.delimiter)
        rows = []
        for line in lines[1:]:
            if line:
                values = parse_line(line, self.delimiter)
                rows.append(dict(zip(headers, values)))
        return rows

    def __iter__(self):
        return iter(self.read())


class CSVWriter:
    def __init__(self, filepath: str, fieldnames: list[str], delimiter: str = ','):
        self.filepath = filepath
        self.fieldnames = fieldnames
        self.delimiter = delimiter

    def _format_field(self, value: str) -> str:
        value = str(value)
        if self.delimiter in value or '"' in value or '\n' in value:
            value = '"' + value.replace('"', '""') + '"'
        return value

    def write(self, rows: list[dict]) -> None:
        with open(self.filepath, 'w', encoding='utf-8') as f:
            f.write(self.delimiter.join(self.fieldnames) + '\n')
            for row in rows:
                line = self.delimiter.join(
                    self._format_field(row.get(k, '')) for k in self.fieldnames
                )
                f.write(line + '\n')

    def append_row(self, row: dict) -> None:
        with open(self.filepath, 'a', encoding='utf-8') as f:
            line = self.delimiter.join(
                self._format_field(row.get(k, '')) for k in self.fieldnames
            )
            f.write(line + '\n')
