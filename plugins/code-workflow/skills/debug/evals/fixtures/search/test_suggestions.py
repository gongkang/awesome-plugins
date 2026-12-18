import unittest

from suggestions import Suggestions


class SuggestionsTests(unittest.TestCase):
    def test_latest_result(self):
        state = Suggestions()
        request = state.edit("北")
        state.received(request, ["北海"])
        self.assertEqual(state.items, ["北海"])

    def test_clear(self):
        state = Suggestions()
        request = state.edit("北")
        state.received(request, ["北海"])
        self.assertIsNone(state.edit(""))
        self.assertEqual(state.items, [])
