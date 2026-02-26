
def findKey(k, t):
    if t is None:
        raise ValueError("no tree")
    if k is None:
        raise ValueError("null key")
    current_value = 0
    try:
        while current_value < len(t) and t[current_value] is not None:
            if t[current_value] == k:
                return current_value
            if k < t[current_value]:
                current_value = (current_value * 2) + 1
            elif k > t[current_value]:
                current_value = (current_value * 2) + 2
        raise LookupError("not in tree")
    except TypeError:
        raise Exception("tree error") from None


def addKey(k, t):
    if t is None:
        raise ValueError("no tree")
    if k is None:
        raise ValueError("null key")
    if not t:
        return [k]
    new_t = t.copy()

    def insert_index(current_index, key):
        if current_index >= len(new_t):
            new_t.extend([None] * (current_index - len(new_t) + 1))
        if new_t[current_index] is None:
            new_t[current_index] = key
            return
        if key == new_t[current_index]:
            return
        try:
            if key < new_t[current_index]:
                insert_index((current_index * 2) + 1, key)
            else:
                insert_index((current_index * 2) + 2, key)
        except TypeError:
            raise Exception("tree error") from None

    insert_index(0, k)
    while new_t and new_t[-1] is None:
        new_t.pop()
    return new_t


def deleteKey(k, t):
    if t is None:
        raise ValueError("no tree")
    if k is None:
        raise ValueError("null key")
    if not t:
        raise LookupError("not in tree")

    new_t = t.copy()

    def min_val(index):
        while (index * 2) + 1 < len(new_t) and \
              (new_t[(index * 2) + 1] is not None):
            index = (index * 2) + 1
        return index

    def delete_function(index):
        if index >= len(new_t) or new_t[index] is None:
            return None
        try:
            if k < new_t[index]:
                return delete_function((index * 2) + 1)
            elif k > new_t[index]:
                return delete_function((index * 2) + 2)
            else:
                if ((index * 2) + 1 >= len(new_t) or
                   new_t[(index * 2) + 1] is None) and \
                   ((index * 2) + 2 >= len(new_t) or
                   new_t[(index * 2) + 2] is None):
                    new_t[index] = None
                    return index
                if (index * 2) + 2 < len(new_t) and \
                   new_t[(index * 2) + 2] is not None:
                    min = min_val((index * 2) + 2)
                    new_t[index] = new_t[min]
                    new_t[min] = None
                    return index
                else:
                    new_t[index] = new_t[(index * 2) + 1]
                    new_t[(index * 2) + 1] = None
                    return index
        except TypeError:
            raise LookupError("tree error") from None

    delete = delete_function(0)
    if delete is None:
        raise LookupError("not in tree")

    while new_t and new_t[-1] is None:
        new_t.pop()
    return new_t
