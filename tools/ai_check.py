#!/usr/bin/env python3
"""Эвристическая проверка Python-кода на признаки ИИ-генерации.

Утилита AI-ревьюера: ищет характерные маркеры LLM-текстов в комментариях
и docstring, а также нетипичную для начинающих «идеальную» структуру
(полные аннотации типов, Google-style docstring). Отчёт — повод задать
автору вопросы, а не приговор.

Использование:
    python tools/ai_check.py <файл или папка> [<файл или папка> ...]
    python tools/ai_check.py --baseline <папка> [<папка> ...] <файлы>

Строки, дословно совпадающие со строками материалов курса (по умолчанию
homework/, classwork/, templates/), маркерами не считаются: заготовки ДЗ
уже содержат docstring и тире «—» — ученик мог просто сохранить их
при копировании шаблона.
"""

from __future__ import annotations

import argparse
import ast
import io
import sys
import token
import tokenize
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_BASELINES = ("homework", "classwork", "templates")

# Фразы, характерные для LLM-текстов (в комментариях и docstring), вес 2.
PHRASES = [
    # русские
    "давайте", "обратите внимание", "обратим внимание", "важно отметить",
    "важно заметить", "стоит отметить", "подчеркнём", "таким образом",
    "итак,", "шаг за шагом", "по запросу", "как просили", "данное решение",
    "данная функция", "данный код", "данный метод", "не стесняйтесь",
    "приятного кодинга", "надеюсь, это", "здравствуйте",
    # английские
    "note that", "it's worth noting", "let's", "we'll", "here's",
    "as requested", "this function is responsible", "in this implementation",
    "step-by-step", "step by step", "i've implemented",
    "i have implemented", "feel free", "happy coding", "hope this helps",
    "as an ai", "sure!", "certainly!",
]

# Секции Google-style docstring — сильный маркер (вес 2).
GOOGLE_SECTIONS = ("args:", "parameters:", "raises:")

# Жёсткие лимиты, чтобы один «разговорчивый» файл не забил весь счёт
# (и чтобы подражание стилю курса — тире «—» в шапках — не давало
# ложного «среднего» вердикта).
MAX_EMOJI = 3
MAX_DASH = 3


def is_emoji(ch: str) -> bool:
    """True для эмодзи (основные диапазоны Unicode)."""
    cp = ord(ch)
    return (
        0x1F000 <= cp <= 0x1FAFF
        or 0x2600 <= cp <= 0x27BF
        or 0x2B00 <= cp <= 0x2BFF
        or cp in (0x2728, 0x2757, 0x2755)
    )


def extract_items(source: str):
    """Вернуть ([(lineno, text), ...], ast-дерево или None).

    Каждый комментарий и каждая строка каждого docstring — отдельный элемент.
    """
    items = []
    try:
        for tok in tokenize.generate_tokens(io.StringIO(source).readline):
            if tok.type == token.COMMENT:
                items.append((tok.start[0], tok.string))
    except (tokenize.TokenError, IndentationError, SyntaxError, ValueError):
        pass
    try:
        tree = ast.parse(source)
    except (SyntaxError, ValueError):
        return items, None
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.FunctionDef,
                            ast.AsyncFunctionDef, ast.ClassDef)):
            first = node.body[0] if node.body else None
            if (isinstance(first, ast.Expr)
                    and isinstance(first.value, ast.Constant)
                    and isinstance(first.value.value, str)):
                start = first.lineno
                for i, line in enumerate(first.value.value.splitlines()):
                    items.append((start + i, line))
    return items, tree


def load_baseline(baseline_dirs) -> set:
    """Множество «эталонных» строк материалов курса (срезанных по краям)."""
    lines = set()
    for d in baseline_dirs:
        root = Path(d)
        if not root.exists():
            continue
        for p in sorted(root.rglob("*")):
            if p.suffix in (".py", ".md") and p.is_file():
                try:
                    text = p.read_text(encoding="utf-8", errors="ignore")
                except OSError:
                    continue
                for ln in text.splitlines():
                    ln = ln.strip()
                    if ln:
                        lines.add(ln)
    return lines


def check_file(path: Path, baseline: set):
    """Проверить один файл. Возвращает (findings, score, note)."""
    findings = []
    try:
        source = path.read_text(encoding="utf-8", errors="ignore")
    except OSError as e:
        return [], 0, f"не прочитан: {e}"
    if path.suffix != ".py":
        return [], 0, "не .py — пропущен"

    src_lines = {}
    for i, ln in enumerate(source.splitlines(), start=1):
        src_lines[i] = ln

    def inherited(lineno: int) -> bool:
        return src_lines.get(lineno, "").strip() in baseline

    items, tree = extract_items(source)
    if tree is None:
        findings.append((0, 0, "файл не разобран (синтаксическая ошибка) — "
                               "проверка только по комментариям"))

    google_hits = set()
    emoji_seen = 0
    dash_seen = 0
    separator_seen = 0

    for lineno, text in items:
        if inherited(lineno):
            continue
        low = text.lower()

        # 1. Фразы-маркеры LLM — вес 2, не более одной на строку.
        for phrase in PHRASES:
            if phrase in low:
                findings.append((lineno, 2, f"фраза-маркер «{phrase}»"))
                break

        # 2. Эмодзи в комментариях/docstring — вес 2 (до MAX_EMOJI).
        found_emoji = [ch for ch in text if is_emoji(ch)]
        if found_emoji and emoji_seen < MAX_EMOJI:
            findings.append((lineno, 2, "эмодзи в комментарии/docstring: "
                                       + "".join(found_emoji[:5])))
            emoji_seen += 1

        # 3. Типографское тире «—» — вес 1 (до MAX_DASH).
        if "—" in text and dash_seen < MAX_DASH:
            findings.append((lineno, 1, "типографское тире «—» в "
                                        "комментарии/docstring"))
            dash_seen += 1

        # 4. Секции Google-style docstring.
        for sect in GOOGLE_SECTIONS:
            if sect in low:
                google_hits.add(sect)

    if google_hits:
        findings.append((0, 2, "Google-style docstring ("
                               + ", ".join(sorted(google_hits)) + ")"))

    # 5. Разделители секций вида «# --- ... ---» / «# ====» — вес 1.
    for lineno, text in items:
        if inherited(lineno):
            continue
        stripped = text.lstrip("# ")
        if (text.startswith("#") and len(text.strip()) > 6
                and (stripped.startswith("---") or stripped.startswith("==="))
                and separator_seen == 0):
            findings.append((lineno, 1, "разделитель секций в стиле "
                                        "сгенерированного кода"))
            separator_seen = 1

    # 6. Полные аннотации типов на всех новых функциях — вес 2.
    if tree is not None:
        funcs = [n for n in ast.walk(tree)
                 if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]
        new_funcs = [fn for fn in funcs
                     if src_lines.get(fn.lineno, "").strip() not in baseline]
        if len(new_funcs) >= 2 and _all_typed(new_funcs):
            findings.append((new_funcs[0].lineno, 2,
                            f"полные аннотации типов на всех "
                            f"{len(new_funcs)} новых функциях — нетипично "
                            f"для начинающих"))

    findings.sort(key=lambda f: (f[0], -f[1]))
    score = sum(w for _, w, _ in findings)
    return findings, score, None


def _all_typed(funcs) -> bool:
    """Все ли параметры аннотированы во всех функциях."""
    for fn in funcs:
        a = fn.args
        args = a.posonlyargs + a.args + a.kwonlyargs
        if a.vararg is not None:
            args.append(a.vararg)
        if a.kwarg is not None:
            args.append(a.kwarg)
        if args and args[0].arg in ("self", "cls"):
            args = args[1:]
        if not args:
            continue
        if any(arg.annotation is None for arg in args):
            return False
    return True


def verdict(score: int) -> str:
    if score >= 6:
        return "высокая вероятность ИИ-генерации"
    if score >= 3:
        return "средняя — стоит посмотреть глазами"
    return "низкая вероятность ИИ-генерации"


def collect_py(paths):
    files, skipped = [], []
    for p in paths:
        path = Path(p)
        if path.is_dir():
            files.extend(sorted(path.rglob("*.py")))
        elif path.suffix == ".py":
            files.append(path)
        else:
            skipped.append(path)
    return files, skipped


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Эвристическая проверка Python-кода на признаки "
                    "ИИ-генерации.")
    parser.add_argument("paths", nargs="+", metavar="ФАЙЛ_ИЛИ_ПАПКА",
                        help="файлы или папки для проверки")
    parser.add_argument("--baseline", action="append", default=None,
                        metavar="ПАПКА",
                        help="папка с материалами курса (можно несколько); "
                             "по умолчанию homework/, classwork/, templates/ "
                             "от корня репозитория")
    args = parser.parse_args(argv)

    baseline_dirs = args.baseline
    if not baseline_dirs:
        baseline_dirs = [REPO_ROOT / d for d in DEFAULT_BASELINES]
    baseline = load_baseline(baseline_dirs)

    files, skipped = collect_py(args.paths)
    files = sorted(set(files))
    if not files:
        print("Нет .py файлов для проверки.")
        return 0

    print("Проверка на ИИ-контент (эвристика)")
    print("Отчёт — повод задать вопросы, не приговор.")
    print()

    total = 0
    per_file = []
    for path in files:
        findings, score, note = check_file(path, baseline)
        total += score
        per_file.append((path, score))
        print(f"Файл: {path}")
        if note:
            print(f"  {note}")
        for lineno, weight, message in findings:
            place = f"строка {lineno}" if lineno else "файл"
            print(f"  [{place}, вес {weight}] {message}")
        print(f"  Баллы: {score} — {verdict(score)}")
        print()

    for path in skipped:
        print(f"Файл: {path} — не .py, пропущен")
    if skipped:
        print()

    worst = max(per_file, key=lambda x: x[1])
    print(f"Итого: {len(files)} файл(ов), {total} баллов. "
          f"Наибольший: {worst[0]} ({worst[1]} баллов, {verdict(worst[1])}).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
