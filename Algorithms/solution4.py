def radix_base(values_to_sort, base):
    if values_to_sort is None or not values_to_sort or base < 2:
        raise ValueError("invalid arguments")
    if not isinstance(base, int):
        raise ValueError("invalid arguments")
    if not all(isinstance(i, int) for i in values_to_sort):
        raise ValueError("invalid arguments")
    if any(i < 0 for i in values_to_sort):
        raise ValueError("invalid list element")

    maxvalue = max(values_to_sort)
    if maxvalue > 0:
        digitlength = 0
        temp = maxvalue
        while temp > 0:
            digitlength += 1
            temp //= base
    else:
        digitlength = 1
    radix_sort(digitlength, values_to_sort, base)
    return values_to_sort


def radix_sort(digitlength, values, base):
    for place in range(digitlength):
        counter_array(values, base ** place, base)


def counter_array(values, place, base):
    n = len(values)
    output = [0] * n
    count = [0] * base

    if place == 0:
        place = 1

#counts the occurences of each digit
    for i in range(n):
        digit = (values[i] // place) % base
        count[digit] += 1

#sums up the count at each position
    for i in range(1, base):
        count[i] += count[i - 1]

#placing items into the output
    for i in range(n - 1, -1, -1):
        digit = (values[i] // place) % base
        count[digit] -= 1
        output[count[digit]] = values[i]

#copy sorted results bacl to orginal
    for i in range(n):
        values[i] = output[i]

testlist = [170, 3, 55, 66, 2, 4]
print(testlist)
base = 10
sol = radix_base(testlist, base)
print(sol)