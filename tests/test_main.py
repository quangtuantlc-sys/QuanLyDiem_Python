import os
import sys
import unittest

sys.path.insert(
    0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../src"))
)

from main import tinh_diem_trung_binh, xep_loai


class TestQuanLyDiem(unittest.TestCase):

    def test_tinh_diem_trung_binh(self):
        self.assertEqual(tinh_diem_trung_binh(10.0, 10.0), 10.0)
        self.assertEqual(tinh_diem_trung_binh(8.5, 8.0), 8.25)
        self.assertEqual(tinh_diem_trung_binh(5.5, 5.0), 5.25)

    def test_xep_loai(self):
        self.assertEqual(xep_loai(10.0), "Gioi")
        self.assertEqual(xep_loai(8.0), "Gioi")
        self.assertEqual(xep_loai(7.25), "Kha")
        self.assertEqual(xep_loai(5.25), "Trung binh")
        self.assertEqual(xep_loai(4.0), "Yeu")


if __name__ == "__main__":
    unittest.main()
