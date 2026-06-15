import sys, os, tempfile
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../rendu')))
import unittest

try:
    from csv_parser import CSVReader, CSVWriter, parse_line
    SKIP = False
except ImportError:
    SKIP = True

@unittest.skipIf(SKIP, "csv_parser.py not found in rendu/")
class TestCSVParser(unittest.TestCase):

    def test_parse_simple(self):
        self.assertEqual(parse_line("a,b,c"), ["a", "b", "c"])

    def test_parse_quoted_comma(self):
        self.assertEqual(parse_line('"Smith, John",25,Lyon'), ["Smith, John", "25", "Lyon"])

    def test_parse_empty_field(self):
        result = parse_line("a,,c")
        self.assertEqual(result[1], "")

    def test_reader_basic(self):
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
            f.write("name,age\nAlice,30\nBob,25\n")
            path = f.name
        rows = CSVReader(path).read()
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[0]["name"], "Alice")
        self.assertEqual(rows[0]["age"], "30")
        os.unlink(path)

    def test_reader_empty_file(self):
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
            path = f.name
        rows = CSVReader(path).read()
        self.assertEqual(rows, [])
        os.unlink(path)

    def test_writer_and_reader_roundtrip(self):
        with tempfile.NamedTemporaryFile(suffix='.csv', delete=False) as f:
            path = f.name
        data = [{"name": "Alice", "age": "30"}, {"name": "Bob", "age": "25"}]
        CSVWriter(path, fieldnames=["name", "age"]).write(data)
        rows = CSVReader(path).read()
        self.assertEqual(rows, data)
        os.unlink(path)

    def test_reader_iter(self):
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
            f.write("x,y\n1,2\n3,4\n")
            path = f.name
        count = sum(1 for _ in CSVReader(path))
        self.assertEqual(count, 2)
        os.unlink(path)

    def test_quoted_field_in_roundtrip(self):
        with tempfile.NamedTemporaryFile(suffix='.csv', delete=False) as f:
            path = f.name
        data = [{"name": "Smith, John", "city": "New York"}]
        CSVWriter(path, fieldnames=["name", "city"]).write(data)
        rows = CSVReader(path).read()
        self.assertEqual(rows[0]["name"], "Smith, John")
        os.unlink(path)


if __name__ == "__main__":
    unittest.main()
