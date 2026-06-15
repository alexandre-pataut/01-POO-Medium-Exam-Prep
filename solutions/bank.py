from datetime import datetime


class InvalidAmount(Exception):
    pass


class InsufficientFunds(Exception):
    pass


class BankAccount:
    def __init__(self, owner: str, initial_balance: float = 0.0):
        self.owner = owner
        self._balance = float(initial_balance)
        self._history = []
        if initial_balance > 0:
            self._log("initial deposit", initial_balance)

    def deposit(self, amount: float) -> float:
        if amount <= 0:
            raise InvalidAmount("Amount must be strictly positive")
        self._balance += amount
        self._log("deposit", amount)
        return self._balance

    def withdraw(self, amount: float) -> float:
        if amount <= 0:
            raise InvalidAmount("Amount must be strictly positive")
        if amount > self._balance:
            raise InsufficientFunds(
                f"balance {self._balance}, requested {amount}"
            )
        self._balance -= amount
        self._log("withdrawal", amount)
        return self._balance

    def transfer(self, target: 'BankAccount', amount: float) -> None:
        self.withdraw(amount)
        target.deposit(amount)
        self._history[-1]["type"] = "transfer out"
        target._history[-1]["type"] = "transfer in"

    @property
    def balance(self) -> float:
        return self._balance

    def get_history(self) -> list[dict]:
        return list(self._history)

    def _log(self, transaction_type: str, amount: float) -> None:
        self._history.append({
            "type": transaction_type,
            "amount": amount,
            "balance": self._balance,
            "timestamp": datetime.now().isoformat(),
        })

    def __repr__(self) -> str:
        return f"BankAccount(owner={self.owner!r}, balance={self._balance})"

    def __lt__(self, other: 'BankAccount') -> bool:
        return self._balance < other._balance

    def __eq__(self, other: 'BankAccount') -> bool:
        if not isinstance(other, BankAccount):
            return False
        return self._balance == other._balance
