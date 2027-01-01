import unittest
from order import render


class RenderTest(unittest.TestCase):
    def test_render(self):
        self.assertEqual(render({"id": 1001, "amount_cents": 1299}), "12.99")
