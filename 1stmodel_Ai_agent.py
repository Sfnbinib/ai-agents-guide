import os, json, re, io, warnings, pathlib, sys
from typing import List, Dict, Any
import pandas as pd
import numpy as np
import requests
warnings.filterwarnings("ignore")

# Load .env file if it exists
env_path = pathlib.Path(__file__).parent / ".env"
if env_path.exists():
    for line in env_path.read_text().splitlines():
        if "=" in line and not line.strip().startswith("#"):
            key, value = line.split("=", 1)
            os.environ[key.strip()] = value.strip()

OLLAMA_URL = os.environ.get("OLLAMA_URL", "http://localhost:11434")
DEFAULT_MODEL = os.environ.get("OLLAMA_MODEL", "gemma3:4b")  # поменяй на свою из списка

# ---------- утилиты ----------
def read_table(path: str) -> pd.DataFrame:
    p = pathlib.Path(path)
    if not p.exists():
        raise FileNotFoundError(p)
    if p.suffix.lower() in [".csv", ".tsv"]:
        sep = "\t" if p.suffix.lower()==".tsv" else ","
        return pd.read_csv(p, sep=sep)
    if p.suffix.lower() in [".parquet", ".pq"]:
        return pd.read_parquet(p)
    if p.suffix.lower() in [".xlsx", ".xls"]:
        return pd.read_excel(p)
    if p.suffix.lower() in [".jsonl", ".ndjson"]:
        import json
        lines = []
        with open(p, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if line:
                    try:
                        lines.append(json.loads(line))
                    except json.JSONDecodeError:
                        # Skip malformed JSON lines
                        continue
        return pd.DataFrame(lines)
    raise ValueError(f"Unsupported format: {p.suffix}")

def save_table(df: pd.DataFrame, path: str):
    p = pathlib.Path(path)
    if p.suffix.lower() in [".csv", ".tsv", ""]:
        df.to_csv(p.with_suffix(".csv"), index=False)
        return str(p.with_suffix(".csv"))
    if p.suffix.lower() in [".parquet", ".pq"]:
        df.to_parquet(p, index=False)
        return str(p)
    if p.suffix.lower() in [".xlsx"]:
        df.to_excel(p, index=False)
        return str(p)
    # по умолчанию CSV
    df.to_csv(p.with_suffix(".csv"), index=False)
    return str(p.with_suffix(".csv"))

def profile(df: pd.DataFrame, max_card=30) -> Dict[str, Any]:
    info = {
        "shape": list(df.shape),
        "columns": [],
        "sample_head": df.head(5).astype(str).to_dict(orient="records")
    }
    for c in df.columns:
        s = df[c]
        col = {
            "name": c,
            "dtype": str(s.dtype),
            "n_null": int(s.isna().sum()),
            "n_unique": int(s.nunique(dropna=True)),
        }
        # частоты категорий, если немного уникальных
        if s.nunique(dropna=True) <= max_card:
            top_values = s.value_counts(dropna=False).head(10)
            # Convert index to string to avoid JSON serialization issues
            col["top_values"] = {str(k): int(v) for k, v in top_values.items()}
        # попытка распознать даты
        col["looks_like_date"] = bool(re.search(r"date|time|timestamp|dt|_at$", c, re.I))
        info["columns"].append(col)
    return info

def check_ollama_available() -> bool:
    """Проверяет доступность Ollama"""
    try:
        response = requests.get(f"{OLLAMA_URL}/api/version", timeout=5)
        return response.status_code == 200
    except:
        return False

def get_ollama_models() -> List[str]:
    """Получает список доступных моделей"""
    try:
        response = requests.get(f"{OLLAMA_URL}/api/tags", timeout=5)
        if response.status_code == 200:
            data = response.json()
            return [model["name"] for model in data.get("models", [])]
    except:
        pass
    return []

def chat_ollama(messages: List[Dict[str,str]], model=DEFAULT_MODEL, json_mode=False) -> str:
    # Проверяем доступность Ollama
    if not check_ollama_available():
        print(f"⚠️  Ollama недоступен на {OLLAMA_URL}")
        print("   Запустите: ollama serve")
        # Возвращаем mock ответ для демонстрации
        if json_mode:
            return '{"plan": [{"op": "strip_whitespace", "columns": ["name", "email"]}, {"op": "fill_na", "params": {"salary": {"strategy": "median"}}}], "explanation": "Демо режим - Ollama недоступен"}'
        return "Демо режим: Ollama недоступен. Запустите 'ollama serve' для полной функциональности."
    
    # Проверяем модель
    available_models = get_ollama_models()
    if available_models and model not in available_models:
        print(f"⚠️  Модель '{model}' не найдена")
        print(f"   Доступные модели: {available_models}")
        print(f"   Установите модель: ollama pull {model}")
        if json_mode:
            return '{"plan": [{"op": "strip_whitespace", "columns": ["name", "email"]}, {"op": "fill_na", "params": {"salary": {"strategy": "median"}}}], "explanation": "Демо режим - модель не найдена"}'
        return f"Демо режим: модель '{model}' не найдена. Установите: ollama pull {model}"
    
    # Конвертируем messages в простой prompt для /api/generate
    prompt_parts = []
    for msg in messages:
        role = msg.get("role", "user")
        content = msg.get("content", "")
        if role == "system":
            prompt_parts.append(f"System: {content}")
        elif role == "user":
            prompt_parts.append(f"User: {content}")
        elif role == "assistant":
            prompt_parts.append(f"Assistant: {content}")
    
    prompt = "\n\n".join(prompt_parts)
    
    url = f"{OLLAMA_URL}/api/generate"
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False
    }
    if json_mode:
        prompt += "\n\nPlease respond with valid JSON only."
        payload["prompt"] = prompt
    
    try:
        r = requests.post(url, json=payload, timeout=120)
        r.raise_for_status()
        data = r.json()
        return data["response"]
    except requests.exceptions.HTTPError as e:
        if "404" in str(e):
            print(f"⚠️  Модель '{model}' не найдена на сервере")
            print(f"   Установите: ollama pull {model}")
            if json_mode:
                return '{"plan": [{"op": "strip_whitespace", "columns": ["name", "email"]}, {"op": "fill_na", "params": {"salary": {"strategy": "median"}}}], "explanation": "Демо режим - модель не найдена"}'
            return f"Демо режим: модель '{model}' не найдена"
        raise

ALLOWED_OPS = {
    "strip_whitespace",      # обрезать пробелы по краям строк
    "to_lower",              # привести текст к нижнему регистру
    "rename_columns",        # переименовать столбцы {old:new}
    "parse_dates",           # распарсить столбцы-даты ["col1","col2"]
    "fill_na",               # заполнить NA стратегией: {"col": {"strategy":"median|mean|mode|constant","value":...}}
    "drop_duplicates",       # удалить дубли
    "drop_rows_with_na",     # удалить строки с NA в указанных столбцах ["colA","colB"]
    "cast_types",            # приведения типов: {"col":"int|float|string|category|bool"}
}

SYSTEM_PROMPT = """You are a data-cleaning planner. 
Given a data profile and a natural language request, produce a STRICT JSON plan with a list of operations.
Only use the allowed ops and required schemas.

ALLOWED_OPS:
- strip_whitespace: {"op":"strip_whitespace","cols":["colA","colB"]} (if omitted, applies to all object/string columns)
- to_lower: {"op":"to_lower","cols":["colA","colB"]}
- rename_columns: {"op":"rename_columns","map":{"Old Name":"new_name"}}
- parse_dates: {"op":"parse_dates","cols":["order_date","signup_at"],"format":null}  # format optional
- fill_na: {"op":"fill_na","rules":{"price":{"strategy":"median"},"city":{"strategy":"mode"},"note":{"strategy":"constant","value":""}}}
- drop_duplicates: {"op":"drop_duplicates","subset":null}  # subset optional
- drop_rows_with_na: {"op":"drop_rows_with_na","cols":["must_have"]}
- cast_types: {"op":"cast_types","rules":{"id":"int","price":"float","flag":"bool","city":"category"}}

Return JSON with shape:
{"plan":[ ...ops... ], "comment":"short rationale"}
Do NOT include markdown, code fences, or text outside JSON.
"""

def build_plan(df: pd.DataFrame, user_request: str, model=DEFAULT_MODEL) -> Dict[str, Any]:
    prof = profile(df)
    messages = [
        {"role":"system","content":SYSTEM_PROMPT},
        {"role":"user","content":json.dumps({
            "user_request": user_request,
            "profile": prof
        }, ensure_ascii=False)}
    ]
    raw = chat_ollama(messages, model=model, json_mode=True)
    # иногда модели всё равно заворачивают в ```json ... ```
    raw = raw.strip()
    raw = re.sub(r"^```json|```$", "", raw, flags=re.I).strip()
    try:
        data = json.loads(raw)
    except Exception:
        # fallback: попробуем выдрать JSON через регулярку
        m = re.search(r"\{.*\}", raw, flags=re.S)
        if not m:
            raise ValueError(f"Model returned non-JSON: {raw[:500]}")
        data = json.loads(m.group(0))
    return data

def validate_plan(plan: Dict[str, Any]):
    if "plan" not in plan or not isinstance(plan["plan"], list):
        raise ValueError("Plan must have list under 'plan'")
    for step in plan["plan"]:
        if "op" not in step or step["op"] not in ALLOWED_OPS:
            raise ValueError(f"Unsupported op: {step}")
    return True

# ---------- применение шагов ----------
def apply_steps(df: pd.DataFrame, plan: Dict[str, Any]) -> pd.DataFrame:
    out = df.copy()
    for step in plan["plan"]:
        op = step["op"]
        if op == "strip_whitespace":
            cols = step.get("cols")
            targets = cols or [c for c in out.columns if out[c].dtype==object]
            for c in targets:
                out[c] = out[c].astype(str).str.strip()
        elif op == "to_lower":
            cols = step.get("cols")
            targets = cols or [c for c in out.columns if out[c].dtype==object]
            for c in targets:
                out[c] = out[c].astype(str).str.lower()
        elif op == "rename_columns":
            mapping = step.get("map", {})
            out = out.rename(columns=mapping)
        elif op == "parse_dates":
            cols = step.get("cols", [])
            fmt = step.get("format")
            for c in cols:
                out[c] = pd.to_datetime(out[c], format=fmt, errors="coerce")
        elif op == "fill_na":
            rules = step.get("rules", {})
            for c, rule in rules.items():
                strat = rule.get("strategy")
                if strat == "median":
                    out[c] = out[c].fillna(out[c].median(numeric_only=True))
                elif strat == "mean":
                    out[c] = out[c].fillna(out[c].mean(numeric_only=True))
                elif strat == "mode":
                    out[c] = out[c].fillna(out[c].mode(dropna=True).iloc[0] if not out[c].mode(dropna=True).empty else out[c])
                elif strat == "constant":
                    out[c] = out[c].fillna(rule.get("value"))
        elif op == "drop_duplicates":
            subset = step.get("subset")
            out = out.drop_duplicates(subset=subset)
        elif op == "drop_rows_with_na":
            cols = step.get("cols")
            out = out.dropna(subset=cols)
        elif op == "cast_types":
            rules = step.get("rules", {})
            mapper = {"int":"Int64", "float":"float64", "string":"string", "category":"category", "bool":"boolean"}
            for c, t in rules.items():
                if t == "category":
                    out[c] = out[c].astype("category")
                else:
                    out[c] = out[c].astype(mapper.get(t, t), copy=False)
        else:
            # защищаемся от неизвестных операций
            raise ValueError(f"Unsupported op in runtime: {op}")
    return out

# ---------- аналитика ----------
def basic_report(df: pd.DataFrame, out_path="report.txt"):
    lines = []
    lines.append(f"Rows: {len(df)}, Columns: {len(df.columns)}\n")
    desc = df.describe(include="all").transpose()
    lines.append("=== Describe ===")
    lines.append(desc.to_string())
    # корреляции по числам
    num = df.select_dtypes(include=[np.number])
    if num.shape[1] >= 2:
        corr = num.corr(numeric_only=True)
        lines.append("\n=== Correlations (numeric) ===")
        lines.append(corr.to_string())
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    return out_path

# ---------- CLI ----------
HELP = """
Usage:
  python agent.py <path_to_data> [--request "текст пожеланий"] [--analyze] [--output cleaned.csv] [--model gemma3:4b]

Примеры:
  python agent.py data.csv --request "приведи все строки к нижнему регистру, распарси order_date, заполни NA в price медианой"
  python agent.py sales.xlsx --analyze
"""

def main():
    if len(sys.argv) < 2 or sys.argv[1] in {"-h","--help"}:
        print(HELP); return
    path = sys.argv[1]
    user_request = " ".join(sys.argv[sys.argv.index("--request")+1:]) if "--request" in sys.argv else "auto clean typical issues"
    analyze = "--analyze" in sys.argv
    model = DEFAULT_MODEL
    if "--model" in sys.argv:
        model = sys.argv[sys.argv.index("--model")+1]
    out_name = "cleaned.csv"
    if "--output" in sys.argv:
        out_name = sys.argv[sys.argv.index("--output")+1]

    print(f"[1/4] load: {path}")
    df = read_table(path)

    print(f"[2/4] plan with {model} (offline via Ollama)")
    plan = build_plan(df, user_request=user_request, model=model)
    validate_plan(plan)
    print("Plan:", json.dumps(plan, ensure_ascii=False, indent=2))

    print("[3/4] apply cleaning steps")
    df2 = apply_steps(df, plan)
    out_file = save_table(df2, out_name)
    print(f"Saved cleaned data → {out_file}")

    if analyze:
        print("[4/4] basic analysis")
        rep = basic_report(df2, "report.txt")
        print(f"Report → {rep}")

if __name__ == "__main__":
    main()




