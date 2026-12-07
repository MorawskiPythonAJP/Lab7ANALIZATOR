from pathlib import Path

def read():
    path = "dane/przyklad.txt"
    file_path = Path(path)
    try:
        text = file_path.read_text(encoding="utf-8")
    except FileNotFoundError:
        print("Plik nie znaleziony dla ścieżki: " + path)
        return ""
    return text