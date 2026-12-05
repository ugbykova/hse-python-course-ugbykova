# task5.py — Домашняя работа 6, продвинутый уровень.
# Задача 5. Парсер и валидатор конфигурации.


# ============================================================
# Задача 5. Парсер и валидатор конфигурации
# ============================================================
# На вход приходит строка с настройками вида "k=v;k=v;...".
# Например: "host=localhost;port=8080;debug=true".
#
# Подзадачи:
#   5.1. Вернуть список ключей.
#   5.2. Вернуть список значений.
#   5.3. Вернуть True, если все значения непустые.
#   5.4. Вернуть True, если все ключи — только латинские буквы/цифры.
#   5.5. Вернуть True, если строка содержит хотя бы одну цифру.
#   5.6. Вернуть True, если есть ключ "port" и его значение — число
#        (re.fullmatch \d+).
#   5.7. Вернуть True, если есть ключ "host" и его значение
#        непустое и без пробелов.
#   5.8. Вернуть словарь {key: value} для всех пар
#        (предполагая корректный ввод).

import re


def hw_5_1_keys(data: str) -> list[str]:
    """Вернуть список ключей."""
    res = [d.split('=')[0] for d in data.split(';')]
    return res



def hw_5_2_values(data: str) -> list[str]:
    """Вернуть список значений."""
    res = [d.split('=')[1] for d in data.split(';')]
    return res


def hw_5_3_all_nonempty(data: str) -> bool:
    """Вернуть True, если все значения непустые."""
    data = [d.split('=')[1] for d in data.split(';')]
    return True if all(data) else False


def hw_5_4_keys_latin(data: str) -> bool:
    """Вернуть True, если все ключи — только латинские буквы/цифры."""
    data = [d.split('=')[0] for d in data.split(';')]
    return all(re.fullmatch(r'^[a-zA-Z0-9]+$', d) for d in data)


def hw_5_5_has_digit(data: str) -> bool:
    """Вернуть True, если есть хотя бы одна цифра."""
    return any(re.findall(r'\d', data))


def hw_5_6_port_ok(data: str) -> bool:
    """Вернуть True, если port задан числом."""
    return bool(any(re.findall(r'\bport=\d+\b', data)))


def hw_5_7_host_ok(data: str) -> bool:
    """Вернуть True, если host непустой и без пробелов."""
    for pair in data.split(";"):
        key, value = pair.split("=", 1)
        if key == "host":
            if value != "" and not any(re.findall(r'\s', value)):
                return True 
            else:
                return False 


def hw_5_8_to_dict(data: str) -> dict[str, str]:
    """Вернуть словарь пар ключ=значение."""
    result = {}

    for pairs in data.split(';'):
        key, value = pairs.split('=',1)
        result[key] = value
    return result 


# ============================================================
# Assert-тесты
# ============================================================

if __name__ == "__main__":
    data = "host=localhost;port=8080;debug=true"
    assert hw_5_1_keys(data) == ["host", "port", "debug"]
    assert hw_5_2_values(data) == ["localhost", "8080", "true"]
    assert hw_5_3_all_nonempty(data) is True
    assert hw_5_3_all_nonempty("host=;port=8080") is False
    assert hw_5_4_keys_latin(data) is True
    assert hw_5_4_keys_latin("хост=localhost") is False
    assert hw_5_5_has_digit(data) is True
    assert hw_5_5_has_digit("host=localhost;debug=true") is False
    assert hw_5_6_port_ok(data) is True
    assert hw_5_6_port_ok("host=localhost;port=abc") is False
    assert hw_5_6_port_ok("host=localhost") is False
    assert hw_5_7_host_ok(data) is True
    assert hw_5_7_host_ok("host=;port=8080") is False
    assert hw_5_7_host_ok("host=local host;port=8080") is False
    assert hw_5_8_to_dict(data) == {
        "host": "localhost",
        "port": "8080",
        "debug": "true",
    }

    print("task5 (advanced): все assert-тесты пройдены.")
