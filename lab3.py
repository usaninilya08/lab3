import random
import time

MAX_WORDS = 50
MAX_WORD_LEN = 10


def is_upper(c):
    return 'A' <= c <= 'Z'


def is_lower(c):
    return 'a' <= c <= 'z'


def is_letter(c):
    return is_upper(c) or is_lower(c)


def is_digit(c):
    return '0' <= c <= '9'


def is_alnum(c):
    return is_letter(c) or is_digit(c)


def is_space(c):
    return c == ' ' or c == '\n' or c == '\t' or c == '\r'


def to_lower(c):
    if is_upper(c):
        return chr(ord(c) + 32)
    return c


def to_upper(c):
    if is_lower(c):
        return chr(ord(c) - 32)
    return c


def spaces(k):
    s = ''
    for _ in range(k):
        s += ' '
    return s


def pad_left(s, width):
    return spaces(width - len(s)) + s


def pad_right(s, width):
    return s + spaces(width - len(s))


def str_less(a, b):
    n = len(a) if len(a) < len(b) else len(b)
    for i in range(n):
        ca = ord(to_lower(a[i]))
        cb = ord(to_lower(b[i]))
        if ca != cb:
            return ca < cb
    return len(a) < len(b)


def words_to_text(words, sep=' '):
    res = ''
    for i in range(len(words)):
        if i > 0:
            res += sep
        res += words[i]
    return res


def print_words(words):
    if len(words) == 0:
        print('  (ничего не найдено)')
    else:
        print('  ' + words_to_text(words))


def read_raw_text():
    while True:
        print('Способ ввода: 1 — с клавиатуры, 2 — из файла')
        choice = input('Ваш выбор: ').strip()
        if choice == '1':
            return input('Введите последовательность слов (в конце точка):\n> ')
        if choice == '2':
            path = input('Путь к файлу: ').strip()
            try:
                f = open(path, 'r', encoding='utf-8')
                data = f.read()
                f.close()
                return data
            except OSError as e:
                print('Не удалось открыть файл:', e)
        else:
            print('Нужно ввести 1 или 2.')


def tokenize(raw):
    tokens = []
    i = 0
    n = len(raw)
    while i < n:
        c = raw[i]
        if is_space(c):
            i += 1
        elif is_alnum(c):
            w = ''
            while i < n and is_alnum(raw[i]):
                w += raw[i]
                i += 1
            tokens.append(('w', w))
        else:
            p = ''
            while i < n and not is_alnum(raw[i]) and not is_space(raw[i]):
                p += raw[i]
                i += 1
            tokens.append(('p', p))
    return tokens


def validate(tokens):
    errors = []
    count = 0
    for kind, val in tokens:
        if kind == 'w':
            count += 1
            if len(val) > MAX_WORD_LEN:
                errors.append('Слово «' + val + '» длиннее ' + str(MAX_WORD_LEN) + ' символов.')
    if count < 1:
        errors.append('Не найдено ни одного слова.')
    if count > MAX_WORDS:
        errors.append('Слов больше ' + str(MAX_WORDS) + ' (найдено ' + str(count) + ').')
    return errors


def get_original_words(tokens):
    words = []
    for kind, val in tokens:
        if kind == 'w':
            words.append(val)
    return words


def capitalize_word(w):
    res = ''
    for i in range(len(w)):
        res += to_upper(w[i]) if i == 0 else to_lower(w[i])
    return res


def reduce_punct(p, is_last):
    if p == '...' or p == '\u2026':
        return p
    if is_last:
        return '.'
    return p[0]


def edit_text(tokens):
    words = []
    text = ''
    last_kind = ''
    for idx in range(len(tokens)):
        kind, val = tokens[idx]
        if kind == 'w':
            w = capitalize_word(val)
            words.append(w)
            if last_kind != '':
                text += ' '
            text += w
        else:
            if len(words) == 0:
                continue
            text += reduce_punct(val, idx == len(tokens) - 1)
        last_kind = kind
    if last_kind == 'w':
        text += '.'
    return words, text


def task_reverse(words):
    res = []
    i = len(words) - 1
    while i >= 0:
        res.append(words[i])
        i -= 1
    return res


def task_alphabetical(words):
    res = []
    for w in words:
        res.append(w)
    for i in range(1, len(res)):
        cur = res[i]
        j = i - 1
        while j >= 0 and str_less(cur, res[j]):
            res[j + 1] = res[j]
            j -= 1
        res[j + 1] = cur
    return res


def has_digit(w):
    for i in range(len(w)):
        if is_digit(w[i]):
            return True
    return False


def has_letter(w):
    for i in range(len(w)):
        if is_letter(w[i]):
            return True
    return False


def task_no_digits(words):
    res = []
    for w in words:
        if not has_digit(w):
            res.append(w)
    return res


def has_repeated_letters(w):
    for i in range(len(w)):
        if not is_letter(w[i]):
            continue
        for j in range(i + 1, len(w)):
            if to_lower(w[i]) == to_lower(w[j]):
                return True
    return False


def task_repeated_letters(words):
    res = []
    for w in words:
        if has_repeated_letters(w):
            res.append(w)
    return res


def first_letter_repeats(w):
    if len(w) == 0 or not is_letter(w[0]):
        return False
    first = to_lower(w[0])
    for j in range(1, len(w)):
        if to_lower(w[j]) == first:
            return True
    return False


def task_first_letter_repeats(words):
    res = []
    for w in words:
        if first_letter_repeats(w):
            res.append(w)
    return res


def task_groups(words):
    only_letters = []
    only_digits = []
    mixed = []
    for w in words:
        d = has_digit(w)
        l = has_letter(w)
        if l and not d:
            only_letters.append(w)
        elif d and not l:
            only_digits.append(w)
        else:
            mixed.append(w)
    return only_letters + only_digits + mixed


def task_first_upper(words):
    res = []
    for w in words:
        if len(w) > 0:
            new_w = to_upper(w[0])
            for i in range(1, len(w)):
                new_w += w[i]
            res.append(new_w)
        else:
            res.append(w)
    return res


def task_lengths(words):
    res = []
    for w in words:
        res.append(len(w))
    return res


def task_delete_chars(words, chars):
    res = []
    for w in words:
        new_w = ''
        for i in range(len(w)):
            remove = False
            for j in range(len(chars)):
                if to_lower(w[i]) == to_lower(chars[j]):
                    remove = True
                    break
            if not remove:
                new_w += w[i]
        res.append(new_w)
    return res


def task_digits_to_letters(words):
    res = []
    for w in words:
        new_w = ''
        for i in range(len(w)):
            c = w[i]
            if is_digit(c) and c != '0':
                new_w += chr(ord('a') + (ord(c) - ord('0')) - 1)
            else:
                new_w += c
        res.append(new_w)
    return res


def task_digits_to_end(words):
    res = []
    for w in words:
        head = ''
        tail = ''
        for i in range(len(w)):
            if is_digit(w[i]):
                tail += w[i]
            else:
                head += w[i]
        res.append(head + tail)
    return res


def task_vertical(words):
    for k in range(len(words)):
        w = words[k]
        for i in range(len(w)):
            print('  ' + w[i])
        if k != len(words) - 1:
            print()


def task_columns(words):
    n = len(words)
    if n == 0:
        return
    cols = 2 if n <= 20 else 3
    rows = (n + cols - 1) // cols
    widths = []
    for c in range(cols):
        mx = 0
        for r in range(rows):
            idx = c * rows + r
            if idx < n and len(words[idx]) > mx:
                mx = len(words[idx])
        widths.append(mx)
    for r in range(rows):
        line = ''
        for c in range(cols):
            idx = c * rows + r
            cell = words[idx] if idx < n else ''
            line += pad_left(cell, widths[c])
            if c != cols - 1:
                line += '    '
        print('  ' + line)


def naive_search(text, pat):
    n, m = len(text), len(pat)
    res = []
    if m == 0 or m > n:
        return res
    for i in range(n - m + 1):
        j = 0
        while j < m and text[i + j] == pat[j]:
            j += 1
        if j == m:
            res.append(i)
    return res


def prefix_function(pat):
    m = len(pat)
    pi = [0] * m
    k = 0
    for i in range(1, m):
        while k > 0 and pat[i] != pat[k]:
            k = pi[k - 1]
        if pat[i] == pat[k]:
            k += 1
        pi[i] = k
    return pi


def kmp_search(text, pat):
    n, m = len(text), len(pat)
    res = []
    if m == 0 or m > n:
        return res
    pi = prefix_function(pat)
    k = 0
    for i in range(n):
        while k > 0 and text[i] != pat[k]:
            k = pi[k - 1]
        if text[i] == pat[k]:
            k += 1
        if k == m:
            res.append(i - m + 1)
            k = pi[k - 1]
    return res


def bad_char_table(pat):
    table = {}
    for i in range(len(pat)):
        table[pat[i]] = i
    return table


def good_suffix_table(pat):
    m = len(pat)
    shift = [0] * (m + 1)
    bpos = [0] * (m + 1)
    i = m
    j = m + 1
    bpos[i] = j
    while i > 0:
        while j <= m and pat[i - 1] != pat[j - 1]:
            if shift[j] == 0:
                shift[j] = j - i
            j = bpos[j]
        i -= 1
        j -= 1
        bpos[i] = j
    j = bpos[0]
    for i in range(m + 1):
        if shift[i] == 0:
            shift[i] = j
        if i == j:
            j = bpos[j]
    return shift


def bm_search(text, pat):
    n, m = len(text), len(pat)
    res = []
    if m == 0 or m > n:
        return res
    bad = bad_char_table(pat)
    shift = good_suffix_table(pat)
    s = 0
    while s <= n - m:
        j = m - 1
        while j >= 0 and pat[j] == text[s + j]:
            j -= 1
        if j < 0:
            res.append(s)
            s += shift[0]
        else:
            by_bad = j - bad.get(text[s + j], -1)
            by_good = shift[j + 1]
            s += by_bad if by_bad > by_good else by_good
    return res


def positions_to_str(pos):
    if len(pos) == 0:
        return 'не найдено'
    res = ''
    for i in range(len(pos)):
        if i > 0:
            res += ', '
        res += str(pos[i])
    return res


def lists_equal(a, b):
    if len(a) != len(b):
        return False
    for i in range(len(a)):
        if a[i] != b[i]:
            return False
    return True


def run_search(text):
    print('Текст для поиска:')
    print('  ' + text)
    pat = input('Введите подстроку для поиска: ')
    if len(pat) == 0:
        print('Подстрока пустая.')
        return
    r1 = naive_search(text, pat)
    r2 = kmp_search(text, pat)
    r3 = bm_search(text, pat)
    print('  Линейный поиск :', positions_to_str(r1))
    print('  КМП            :', positions_to_str(r2))
    print('  Бойер-Мур      :', positions_to_str(r3))
    if lists_equal(r1, r2) and lists_equal(r2, r3):
        print('Результаты всех трёх алгоритмов совпадают.')
    else:
        print('ВНИМАНИЕ: результаты алгоритмов различаются!')


def random_text(n):
    s = ''
    for _ in range(n):
        s += chr(ord('a') + random.randrange(26))
    return s


def repeated(ch, n):
    s = ''
    for _ in range(n):
        s += ch
    return s


def substring_of(text, start, length):
    s = ''
    for i in range(start, start + length):
        s += text[i]
    return s


def measure(func, text, pat, iterations):
    start = time.perf_counter()
    for _ in range(iterations):
        func(text, pat)
    return (time.perf_counter() - start) / iterations * 1000.0


def run_benchmark():
    random.seed(12345)
    text_sizes = [1000, 10000, 100000]
    pat_sizes = [3, 10, 50]

    header = (pad_right('Текст', 22) + pad_left('n', 8) + pad_left('m', 5) +
              pad_left('Линейный, мс', 15) + pad_left('КМП, мс', 12) +
              pad_left('Бойер-Мур, мс', 15) + pad_left('Совпало', 10))
    print(header)
    print(repeated('-', len(header)))

    for kind in range(2):
        for n in text_sizes:
            if kind == 0:
                text = random_text(n)
                label = 'случайный (a-z)'
            else:
                text = repeated('a', n)
                label = 'худший: aaa…a'
            for m in pat_sizes:
                if kind == 0:
                    pat = substring_of(text, n // 2, m)
                else:
                    pat = repeated('a', m - 1) + 'b'
                iterations = max(3, 300000 // n)
                t1 = measure(naive_search, text, pat, iterations)
                t2 = measure(kmp_search, text, pat, iterations)
                t3 = measure(bm_search, text, pat, iterations)
                same = lists_equal(naive_search(text, pat), kmp_search(text, pat)) and \
                    lists_equal(kmp_search(text, pat), bm_search(text, pat))
                print(pad_right(label, 22) + pad_left(str(n), 8) + pad_left(str(m), 5) +
                      pad_left(f'{t1:.4f}', 15) + pad_left(f'{t2:.4f}', 12) +
                      pad_left(f'{t3:.4f}', 15) + pad_left('да' if same else 'НЕТ', 10))
    print()
    print('Выводы (ориентиры для отчёта):')
    print(' - На случайном тексте линейный поиск близок к O(n): несовпадение обычно находится')
    print('   на первом символе; Бойер-Мур выигрывает с ростом длины образца (большие сдвиги).')
    print(' - На «плохом» тексте (aaa…a и образец aa…ab) линейный поиск деградирует до O(n·m),')
    print('   КМП остаётся линейным, Бойер-Мур с таблицей хорошего суффикса тоже быстр.')
    print(' - В Python на малых образцах накладные расходы КМП/БМ (построение таблиц)')
    print('   могут перекрывать выигрыш; на больших n и m преимущество видно чётко.')


def caesar_encrypt(s, k):
    k = k % 26
    res = ''
    for i in range(len(s)):
        c = s[i]
        if is_upper(c):
            res += chr((ord(c) - ord('A') + k) % 26 + ord('A'))
        elif is_lower(c):
            res += chr((ord(c) - ord('a') + k) % 26 + ord('a'))
        else:
            res += c
    return res


def caesar_decrypt(s, k):
    return caesar_encrypt(s, -k)


def run_caesar(default_text):
    s = input('Введите строку (Enter — взять отредактированный текст): ')
    if len(s) == 0:
        s = default_text
    if len(s) == 0:
        print('Строка пустая.')
        return
    try:
        k = int(input('Сдвиг (целое число, можно отрицательное): '))
    except ValueError:
        print('Сдвиг должен быть целым числом.')
        return
    enc = caesar_encrypt(s, k)
    dec = caesar_decrypt(enc, k)
    print('  Исходная       :', s)
    print('  Зашифрованная  :', enc)
    print('  Расшифрованная :', dec)
    print('  Проверка       :', 'расшифровка совпала с исходной' if dec == s else 'ОШИБКА')


class State:
    def __init__(self):
        self.original = []
        self.words = []
        self.text = ''


def do_input(st):
    while True:
        raw = read_raw_text()
        tokens = tokenize(raw)
        errors = validate(tokens)
        if len(errors) == 0:
            break
        print('Ввод не соответствует условиям:')
        for e in errors:
            print('  -', e)
        print('Попробуйте ещё раз.\n')
    st.original = get_original_words(tokens)
    st.words, st.text = edit_text(tokens)
    print('\nИсходные слова (%d):' % len(st.original))
    print_words(st.original)
    print('\nПосле редактирования (пробелы, знаки, регистр):')
    print('  ' + st.text)


def need_data(st):
    if len(st.words) == 0:
        print('Сначала введите последовательность (пункт 1).')
        return False
    return True


def do_selection(st):
    if not need_data(st):
        return
    w = st.words
    print('\n1) Слова в обратном порядке:')
    print_words(task_reverse(w))
    print('\n2) Слова в алфавитном порядке:')
    print_words(task_alphabetical(w))
    print('\n3) Слова без цифр:')
    print_words(task_no_digits(w))
    print('\n4) Слова с одинаковыми буквами:')
    print_words(task_repeated_letters(w))
    print('\n5) Слова, где первая буква встречается ещё раз:')
    print_words(task_first_letter_repeats(w))
    print('\n6) Сначала только буквы, затем только цифры, затем буквы и цифры:')
    print_words(task_groups(w))


def do_transform(st):
    if not need_data(st):
        return
    w = st.words
    print('\n1) Первая буква каждого слова — прописная (исходные слова):')
    print_words(task_first_upper(st.original))
    print('\n2) Количество символов в каждом слове исходной последовательности:')
    for i in range(len(st.original)):
        print('  ' + pad_right(st.original[i], MAX_WORD_LEN + 2) + str(len(st.original[i])))
    chars = input('\n3) Введите символы (буквы/цифры) для удаления из слов: ')
    print_words(task_delete_chars(w, chars))
    print('\n4) Цифры заменены на буквы (1→a, 2→b, …, 9→i; 0 без изменений):')
    print_words(task_digits_to_letters(w))
    print('\n5) Цифры перемещены в конец слов:')
    print_words(task_digits_to_end(w))
    print('\n6) Слова вертикально:')
    task_vertical(w)
    print('\n7) Слова в колонках (выравнивание по правой границе):')
    task_columns(w)


def do_search(st):
    if not need_data(st):
        return
    run_search(st.text)


def do_caesar(st):
    run_caesar(st.text)


def main():
    st = State()
    actions = [
        ('Ввод последовательности (клавиатура / файл) и редактирование', do_input),
        ('Задания на выборку слов', do_selection),
        ('Задания на преобразование слов', do_transform),
        ('Поиск подстроки (линейный, КМП, Бойер-Мур)', do_search),
        ('Сравнение скорости алгоритмов поиска', lambda s: run_benchmark()),
        ('Индивидуальное задание №13: шифр Цезаря', do_caesar),
    ]
    while True:
        print('\n========== Обработка строк ==========')
        for i in range(len(actions)):
            print(' ' + str(i + 1) + '. ' + actions[i][0])
        print(' 0. Выход')
        choice = input('Выберите пункт: ').strip()
        if choice == '0':
            break
        if len(choice) == 1 and '1' <= choice <= str(len(actions)):
            actions[int(choice) - 1][1](st)
        else:
            print('Нет такого пункта.')


if __name__ == '__main__':
    main()
