from threading import Lock


class ProductStore:
    """In-memory dictionary store protected by a lock."""

    def __init__(self):
        self._data = {}
        self._lock = Lock()

    def add(self, key: str, value: str) -> str:
        with self._lock:
            if key in self._data:
                raise KeyError("key already exists")
            self._data[key] = value
            return "OK - record added"

    def get(self, key: str) -> str:
        with self._lock:
            if key not in self._data:
                raise KeyError("invalid key")
            return self._data[key]

    def remove(self, key: str) -> str:
        with self._lock:
            if key not in self._data:
                raise KeyError("invalid key")
            del self._data[key]
            return "OK value deleted"

    def update(self, key: str, value: str) -> str:
        with self._lock:
            if key not in self._data:
                raise KeyError("invalid key")
            self._data[key] = value
            return "OK data updated"

    def list_items(self) -> str:
        with self._lock:
            if not self._data:
                return "DATA|"
            pairs = [f"{key}={value}" for key, value in self._data.items()]
            return "DATA|" + ",".join(pairs)

    def count(self) -> str:
        with self._lock:
            return f"DATA {len(self._data)}"

    def clear(self) -> str:
        with self._lock:
            self._data.clear()
            return "OK all data deleted"

    def pop(self, key: str) -> str:
        with self._lock:
            if key not in self._data:
                raise KeyError("invalid key")
            value = self._data.pop(key)
            return f"DATA {value}"
