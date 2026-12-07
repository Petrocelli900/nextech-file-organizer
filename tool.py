from pathlib import Path
def run(a):
 return {p.name:str(Path(p.suffix.lower().lstrip(".") or "other")/p.name) for p in Path(a[0] if a else ".").iterdir() if p.is_file()}

if __name__ == "__main__":
 import argparse,json
 p=argparse.ArgumentParser(description='Planejamento de organização por extensão, sem mover arquivos')
 p.add_argument("args",nargs="*")
 print(json.dumps(run(p.parse_args().args),ensure_ascii=False,indent=2,default=str))
