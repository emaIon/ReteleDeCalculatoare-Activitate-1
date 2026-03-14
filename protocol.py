from store import ProductStore


def process_command(raw_command: str, store: ProductStore):
    """
    Parse and execute a text command.
    Returns (response, should_close_connection).
    """
    command = raw_command.strip()

    if not command:
        return "ERROR empty command", False

    parts = command.split(maxsplit=2)
    action = parts[0].upper()

    try:
        if action == "ADD":
            if len(parts) < 3:
                return "ERROR usage: ADD <key> <value>", False
            key, value = parts[1], parts[2]
            return store.add(key, value), False

        if action == "GET":
            if len(parts) != 2:
                return "ERROR usage: GET <key>", False
            return f"DATA {store.get(parts[1])}", False

        if action == "REMOVE":
            if len(parts) != 2:
                return "ERROR usage: REMOVE <key>", False
            return store.remove(parts[1]), False

        if action == "LIST":
            if len(parts) != 1:
                return "ERROR usage: LIST", False
            return store.list_items(), False

        if action == "COUNT":
            if len(parts) != 1:
                return "ERROR usage: COUNT", False
            return store.count(), False

        if action == "CLEAR":
            if len(parts) != 1:
                return "ERROR usage: CLEAR", False
            return store.clear(), False

        if action == "UPDATE":
            if len(parts) < 3:
                return "ERROR usage: UPDATE <key> <new_value>", False
            key, value = parts[1], parts[2]
            return store.update(key, value), False

        if action == "POP":
            if len(parts) != 2:
                return "ERROR usage: POP <key>", False
            return store.pop(parts[1]), False

        if action == "QUIT":
            return "BYE connection closed", True

        return "ERROR unknown command", False

    except KeyError as error:
        return f"ERROR {error.args[0]}", False
