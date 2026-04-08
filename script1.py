result = []

def divider(d, z):

    if not isinstance(d, (int, float)) or not isinstance(z, (int, float)):
        raise TypeError("Передано не числове значення")
    if z == 0:
        raise ZeroDivisionError("Ділення на нуль")
    if d < z:
        raise ValueError("Число 'a' менше за 'b'")
    if z > 100:
        raise IndexError("Число 'b' більше 100")
    return d / z


data = {10: 2, 2: 5, "123": 4, 18: 0, 8: 4}

for key in data:
    try:

        res = divider(key, data[key])
        result.append(res)
    except Exception as e:

        print(f"Зловлено виняток: {type(e).__name__} -> {e}")

print("\nКінцевий список результатів:")
print(result)
