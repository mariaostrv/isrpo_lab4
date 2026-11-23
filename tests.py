import unittest
import circle
import triangle
import rectangle
import square


class CircleTest(unittest.TestCase):
    def test_zero_radius_area(self):
        self.assertEqual(circle.area(0), 0)

    def test_radius_three_area(self):
        self.assertAlmostEqual(circle.area(3), 28.274333882308)

    def test_fractional_radius_perimeter(self):
        self.assertAlmostEqual(circle.perimeter(2.5), 15.707963267949)

    def test_zero_radius_perimeter(self):
        self.assertEqual(circle.perimeter(0), 0)


class SquareTest(unittest.TestCase):
    def test_side_six_area(self):
        self.assertEqual(square.area(6), 36)

    def test_fractional_side_area(self):
        self.assertEqual(square.area(1.5), 2.25)

    def test_fractional_side_perimeter(self):
        self.assertEqual(square.perimeter(2.5), 10)

    def test_zero_side_perimeter(self):
        self.assertEqual(square.perimeter(0), 0)


class RectangleTest(unittest.TestCase):
    def test_area(self):
        self.assertEqual(rectangle.area(7, 3), 21)

    def test_zero_width_area(self):
        self.assertEqual(rectangle.area(7, 0), 0)

    def test_perimeter(self):
        self.assertEqual(rectangle.perimeter(7, 3), 20)

    def test_fractional_side_perimeter(self):
        self.assertEqual(rectangle.perimeter(2.5, 4), 13)


class TriangleTest(unittest.TestCase):
    def test_fractional_area(self):
        self.assertEqual(triangle.area(5, 3), 7.5)

    def test_zero_height_area(self):
        self.assertEqual(triangle.area(8, 0), 0)

    def test_perimeter(self):
        self.assertEqual(triangle.perimeter(5, 6, 8), 19)

    def test_fractional_sides_perimeter(self):
        self.assertEqual(triangle.perimeter(2.5, 3.5, 4), 10)
