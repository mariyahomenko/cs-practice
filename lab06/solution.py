from pathlib import PurePath


def count_by_extension(paths: list[str]) -> dict[str, int]:
    """Словарь расширение -> количество файлов."""
    ...


def deepest_path(paths: list[str]) -> str:
    """Путь с наибольшей вложенностью, при равенстве — первый по алфавиту."""
    ...


def human_size(n_bytes: int) -> str:
    """Размер в удобных единицах: 1536 -> '1.5 КБ'."""
    ...
