import time
from functools import lru_cache

from tach_tu_khoa import make_keywords


def count_with_list(text, keywords):
    @lru_cache(maxsize=None)
    def visit(position, word_list):
        if position == len(text):
            return 1
        total = 0
        for word in word_list:
            if text.startswith(word, position):
                total += visit(position + len(word), word_list)
        return total
    return visit(0, keywords)


def count_tuple(text, keywords, maxsize):
    @lru_cache(maxsize=maxsize)
    def visit(position, word_tuple):
        if position == len(text):
            return 1
        total = 0
        for word in word_tuple:
            if text.startswith(word, position):
                total += visit(position + len(word), word_tuple)
        return total
    result = visit(0, tuple(keywords))
    print("cache_info:", visit.cache_info())
    return result


if __name__ == "__main__":
    keywords = make_keywords()
    try:
        count_with_list("sacduphong", keywords)
    except TypeError as error:
        print("Lỗi với list:", error)

    text = "sacduphong" * 10
    print("maxsize=None")
    print("Kết quả:", count_tuple(text, keywords, None))

    print("maxsize=2")
    started = time.perf_counter()
    print("Kết quả:", count_tuple(text, keywords, 2))
    print("Thời gian (giây):", round(time.perf_counter() - started, 6))
