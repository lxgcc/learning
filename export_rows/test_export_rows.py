import unittest

from export_rows import export_rows


def fixture():
    return [{"id": i} for i in range(60_000)]


class ExportRowsTest(unittest.TestCase):
    def test_60k_row_fixture_exports_every_row(self):
        rows = fixture()
        exported = export_rows(rows)
        self.assertEqual(len(exported), len(rows))
        self.assertEqual(exported, rows)


if __name__ == "__main__":
    unittest.main()
