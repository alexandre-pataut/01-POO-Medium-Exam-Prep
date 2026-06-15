class Stack:
    def __init__(self):
        self._nodes = []
        self._head = None

    def push(self, item) -> None:
        if self._head == None:
            self._head = item
        self._nodes.append(item)

    def pop(self) -> any:
        if self._nodes.is_empty():
            raise IndexError
            return None
        item = self._nodes.pop()
        if self._nodes.is_empty():
            self._head = None
        return item

    def peek(self) -> any:
        if self._head.is_empty():
            raise IndexError()
            return
        return self._head

    def is_empty(self) -> bool:
        return len(self._nodes) == 0


    def __len__(self) -> int:
        return len(self._nodes)


    def __repr__(self) -> str:
        print(f"Stack({self._nodes})")

    def __iter__(self):
        return [node for node in self._nodes]