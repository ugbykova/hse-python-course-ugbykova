"""
Задача 3 (advanced). Обработка логов с уровнями.

Лог — список строк "LEVEL:message".

3.1. Верните dict: {уровень: количество записей}.
3.2. Верните список сообщений уровня "ERROR".
3.3. Верните список уровней, отсортированных по
     убыванию частоты (key=lambda).
3.4. Верните True, если есть и "ERROR", и "WARN".
3.5. Верните список сообщений длиной > 4 в верхнем регистре.
"""


def level_counts(logs):
    res = {}
    for line in logs:
        level, mess = line.split(":")
        level = level.strip()
        res[level] = res.get(level, 0) + 1
    return res


def error_messages(logs):
    res = []
    for line in logs:
        level, mess = line.split(":", 1)
        if level == "ERROR" and mess not in res:
            res.append(mess)
    return res


def levels_by_frequency(logs):
    counts = level_counts(logs)
    return sorted(counts, key=lambda level: counts[level], reverse=True)



def has_error_and_warn(logs):
    counts = level_counts(logs)
    return True if "ERROR" in counts and "WARN" in counts else False


def long_messages_upper(logs):
    res = []
    for line in logs:
        level, mess = line.split(":")
        mess = mess.strip()
        if len(mess) > 4: 
            res.append(mess.upper())
    return res


if __name__ == "__main__":
    logs = ["INFO:start", "WARN:slow", "ERROR:fail", "INFO:done", "ERROR:crash"]
    assert level_counts(logs) == {"INFO": 2, "WARN": 1, "ERROR": 2}
    assert error_messages(logs) == ["fail", "crash"]
    assert levels_by_frequency(logs) == ["INFO", "ERROR", "WARN"]
    assert has_error_and_warn(logs) is True
    assert long_messages_upper(logs) == ["START", "CRASH"]
    print("task3 (advanced): все тесты пройдены.")
