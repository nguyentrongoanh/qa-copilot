import pandas as pd


def parse_xlsx(file_path: str) -> str:
    sheets = pd.read_excel(file_path, sheet_name=None)
    text = []

    for name, df in sheets.items():
        text.append(f"[Sheet: {name}]")
        text.append(df.to_string())

    return "\n\n".join(text)
