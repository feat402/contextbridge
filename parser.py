import json
from datetime import datetime

def structure_text(raw_text: str) -> dict:
    lines = [line.strip() for line in raw_text.splitlines() if line.strip()]
    title = lines[0] if lines else "Untitled Document"
    body = " ".join(lines[1:]) if len(lines) > 1 else ""
    
    return {
        "metadata": {
            "title": title,
            "indexed_at": datetime.utcnow().isoformat() + "Z",
            "line_count": len(lines)
        },
        "content": body
    }

if __name__ == "__main__":
    sample = "Archive Note 01\nUnstructured research notes converted into standardized metadata."
    print(json.dumps(structure_text(sample), indent=2, ensure_ascii=False))
