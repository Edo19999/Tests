import unittest
from collections import Counter
from vote import vote  # Предполагается, что ваша функция vote находится в файле vote.py

class TestVoteFunction(unittest.TestCase):
    def test_single_winner(self):
        self.assertEqual(vote([1, 1, 1, 2, 3]), 1)

    def test_multiple_winners(self):
        self.assertEqual(vote([1, 2, 3, 2, 2]), 2)

    def test_no_votes(self):
        self.assertEqual(vote([]), None)  # Проверка на пустой список

    def test_all_equal_votes(self):
        self.assertEqual(vote([1, 1, 2, 2]), 1)  # Если равное количество голосов, возвращаем первое

if __name__ == '__main__':
    unittest.main()
