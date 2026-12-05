# p8_task5.py — Домашняя работа 8, продвинутый уровень.
# Задача 5. Скользящее окно по логу сессий с кортежами.
#
# Сессии — список кортежей (user, start, end), start/end — int.
# Гарантируется, что start <= end, но интервалы могут пересекаться.
#
# Подзадачи:
#   10.1. Вернуть кортеж (min_start, max_end) — общий диапазон времени.
#   10.2. Вернуть список кортежей (user, start, end) в порядке start,
#         при равенстве — по user (сортировка стабильна).
#   10.3. Вернуть максимальное число одновременно активных сессий
#         (через события +1/-1 и while по отсортированным событиям).
#   10.4. Вернуть множество пользователей, у которых был хотя бы
#         один интервал, полностью содержащийся в другом
#         (через двойной while).
#   10.5. Вернуть словарь {user: суммарное время, покрытое
#         объединением его сессий} (учёт пересечений, через while).


def time_span(sessions: list[tuple[str, int, int]]) -> tuple[int | None, int | None]:
    """Общий диапазон времени."""
    if not sessions:
        return(None, None)
    return (min(s[1] for s in sessions), max(s[2] for s in sessions))


def sorted_sessions(sessions: list[tuple[str, int, int]]) -> list[tuple[str, int, int]]:
    """Сортировка по (start, user)."""
    return sorted(sessions, key=lambda s: (s[1], s[0]))


def max_concurrent(sessions: list[tuple[str, int, int]]) -> int:
    """Максимальное число одновременно активных сессий."""
    events = []
    for user, start, end in sessions:
        events.append((start, 1))
        events.append((end, -1))
    events.sort()  

    c = 0
    best = 0
    i = 0
    while i < len(events):
        c += events[i][1]
        if c > best:
            best = c
        i += 1
    return best


def contained_users(sessions: list[tuple[str, int, int]]) -> set[str]:
    """Пользователи с интервалом, вложенным в другой интервал."""
    res = set()
    n = len(sessions)
    i = 0
    while i < n:
        user, start, end = sessions[i]
        j = 0
        while j < n:
            user1, start2, end2 = sessions[j]
            if i != j and start2 <= start and end <= end2 and (start, end) != (start2, end2):
                res.add(user)
                break
            j += 1
        i += 1
    return res


def merged_duration_by_user(sessions: list[tuple[str, int, int]]) -> dict[str, int]:
    """{user: длина объединения его интервалов}."""
    users = {}
    for user, s, e in sessions:
        if user not in users:
            users[user] = []
        users[user].append((s, e))

    result = {}
    for user, intervals in users.items():
        intervals.sort()
        total = 0
        cur_s, cur_e = intervals[0]
        for s, e in intervals[1:]:
            if s <= cur_e:
                cur_e = max(cur_e, e)
            else:
                total += cur_e - cur_s
                cur_s, cur_e = s, e
        result[user] = total + (cur_e - cur_s)
    return result


# ============================================================
# Assert-тесты
# ============================================================

if __name__ == "__main__":
    S = [
        ("alice", 0, 10),
        ("bob", 5, 15),
        ("alice", 20, 30),
        ("carol", 8, 9),
    ]

    assert time_span(S) == (0, 30)
    assert time_span([]) == (None, None)

    assert sorted_sessions(S) == [
        ("alice", 0, 10),
        ("bob", 5, 15),
        ("carol", 8, 9),
        ("alice", 20, 30),
    ]
    assert sorted_sessions([]) == []

    assert max_concurrent(S) == 3
    assert max_concurrent([]) == 0

    assert contained_users(S) == {"carol"}
    assert contained_users([("a", 0, 5), ("b", 0, 5)]) == set()

    assert merged_duration_by_user(S) == {"alice": 20, "bob": 10, "carol": 1}
    assert merged_duration_by_user([("a", 0, 10), ("a", 5, 15)]) == {"a": 15}
    assert merged_duration_by_user([]) == {}

    print("p8_task10 (advanced): все assert-тесты пройдены.")
