
import json
from pathlib import Path
DATA = Path("expenses.json")
def load()->list[dict]:
    if not DATA.exists():
        return[]
    try:
        return json.loads(DATA.read_text())
    except json.JSONDecodeError:
        print("DATA file is corrupted, starting fresh")
        return[]
    def save(items: list[dict])->None:
        DATA.write_text(json.dumps(items,indent=2))
        def add(items:list[dict], title: str,amount: float,category:str)->None:
            if amount<=0:
                raise ValueError("amount must be positive")
            items.append({"title": title,"amount":amount,"catogery":category})
            items = load()
            try:
                add(items, "Lunch", float(input("Amount: ")),"food")
                save(items)
                print("saved",len(items),"expenses")
            except ValueError as err:
                print("Invalid input:",err)
                          
                           