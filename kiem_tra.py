
import unittest
from doanh_so import (
    make_staff,
    display_staff,
    rank_staff,
    add_sales,
    remove_staff,
    best_and_worst,
    count_kpi,
    average_sales
)


class TestDoanhSo(unittest.TestCase):

    def setUp(self):
        self.staff = make_staff()

    def test_make_staff(self):
        self.assertEqual(len(self.staff), 5)

    def test_display_staff(self):
        self.assertEqual(display_staff(self.staff), self.staff)

    def test_rank_staff(self):
        ranked = rank_staff(self.staff)
        self.assertEqual(
            [item[0] for item in ranked],
            ["NV03", "NV01", "NV02", "NV04", "NV05"]
        )
        self.assertEqual(
            [item[0] for item in self.staff],
            ["NV01", "NV02", "NV03", "NV04", "NV05"]
        )

    def test_add_sales(self):
        add_sales(self.staff, "NV01", 30)
        self.assertEqual(self.staff[0][2], 150)

    def test_remove_staff(self):
        remove_staff(self.staff, "NV01")
        self.assertEqual(len(self.staff), 4)

    def test_best_and_worst(self):
        best, worst = best_and_worst(self.staff)
        self.assertEqual(best[0], "NV03")
        self.assertEqual(worst[0], "NV05")

    def test_count_kpi(self):
        self.assertEqual(count_kpi(self.staff, 100), 2)

    def test_average_sales(self):
        self.assertEqual(average_sales(self.staff), 104)


if __name__ == "__main__":
    unittest.main(verbosity=2)
