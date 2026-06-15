import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../rendu')))
import unittest

try:
    from bank import BankAccount, InsufficientFunds, InvalidAmount
    SKIP = False
except ImportError:
    SKIP = True

@unittest.skipIf(SKIP, "bank.py not found in rendu/")
class TestBankAccount(unittest.TestCase):

    def test_initial_balance(self):
        a = BankAccount("Alice", 100)
        self.assertAlmostEqual(a.balance, 100.0)

    def test_deposit(self):
        a = BankAccount("Alice", 0)
        a.deposit(50)
        self.assertAlmostEqual(a.balance, 50.0)

    def test_deposit_returns_balance(self):
        a = BankAccount("Alice", 0)
        result = a.deposit(50)
        self.assertAlmostEqual(result, 50.0)

    def test_withdraw(self):
        a = BankAccount("Alice", 100)
        a.withdraw(30)
        self.assertAlmostEqual(a.balance, 70.0)

    def test_withdraw_insufficient_funds(self):
        with self.assertRaises(InsufficientFunds):
            BankAccount("Alice", 10).withdraw(50)

    def test_invalid_amount_deposit(self):
        with self.assertRaises(InvalidAmount):
            BankAccount("Alice").deposit(-10)

    def test_invalid_amount_zero(self):
        with self.assertRaises(InvalidAmount):
            BankAccount("Alice").deposit(0)

    def test_transfer(self):
        a = BankAccount("Alice", 100)
        b = BankAccount("Bob", 0)
        a.transfer(b, 40)
        self.assertAlmostEqual(a.balance, 60.0)
        self.assertAlmostEqual(b.balance, 40.0)

    def test_transfer_insufficient(self):
        a = BankAccount("Alice", 10)
        b = BankAccount("Bob", 0)
        with self.assertRaises(InsufficientFunds):
            a.transfer(b, 50)

    def test_history_recorded(self):
        a = BankAccount("Alice", 0)
        a.deposit(100)
        a.withdraw(30)
        h = a.get_history()
        self.assertGreaterEqual(len(h), 2)

    def test_comparison_lt(self):
        a = BankAccount("Alice", 100)
        b = BankAccount("Bob", 200)
        self.assertTrue(a < b)

    def test_comparison_eq(self):
        a = BankAccount("Alice", 100)
        b = BankAccount("Bob", 100)
        self.assertEqual(a, b)

    def test_repr(self):
        a = BankAccount("Alice", 100)
        self.assertIn("Alice", repr(a))


if __name__ == "__main__":
    unittest.main()
