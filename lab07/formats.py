import csv
import io
import json


def csv_to_records(text: str) -> list[dict]:
    text = text.strip()
    if not text:
        return []
    reader = csv.reader(io.StringIO(text))
    rows = list(reader)
    header = [h.strip() for h in rows[0]]
    result = []
    for row in rows[1:]:
        if not row:
            continue
        record = {}
        for i, col in enumerate(header):
            record[col] = row[i].strip() if i < len(row) else ""
        result.append(record)
    return result


def _parse_scalar(value: str):
    v = value.strip()
    if v == "":
        return ""
    
    # Отрезаем кавычки, если они есть
    if len(v) >= 2 and v[0] == v[-1] and v[0] in ('"', "'"):
        v = v[1:-1].strip()

    low = v.lower()
    if low in ("true", "yes"):
        return True
    if low in ("false", "no"):
        return False

    # Пробуем целое
    try:
        return int(v)
    except ValueError:
        pass

    # Пробуем дробное с точкой
    try:
        return float(v)
    except ValueError:
        pass
        
    # Пробуем дробное с запятой (3,5 -> 3.5)
    if "," in v:
        try:
            return float(v.replace(",", "."))
        except ValueError:
            pass

    return v


def parse_settings(lines: list[str]) -> dict:
    result = {}
    list_key = None
    for raw in lines:
        line = raw.split("#", 1)[0].rstrip()
        if not line.strip():
            continue
        stripped = line.strip()
        if stripped.startswith("- "):
            if list_key is not None:
                result[list_key].append(_parse_scalar(stripped[2:].strip()))
            continue
        if stripped == "-":
            if list_key is not None:
                result[list_key].append("")
            continue
        if ":" in line:
            key, _, value = line.partition(":")
            key = key.strip()
            value = value.strip()
            if value == "":
                result[key] = []
                list_key = key
            else:
                result[key] = _parse_scalar(value)
                list_key = None
    return result


def merge_by_key(rows: list[dict], extra: dict, key: str = "id") -> list[dict]:
    result = []
    for row in rows:
        k = row.get(key)
        if k is not None and k in extra:
            merged = dict(extra[k])
            merged.update(row)
            result.append(merged)
        else:
            result.append(dict(row))
    return result


def records_to_json(records: list[dict]) -> str:
    return json.dumps(records, ensure_ascii=False, indent=2, sort_keys=True)