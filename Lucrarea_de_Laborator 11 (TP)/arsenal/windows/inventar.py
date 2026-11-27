# A1, A2

from dataclasses import dataclass, asdict 
import json 

CAI_SUSPECTE = ("\\Temp\\", "\\Roaming\\")

@dataclass 
class Proces: 
    pid: int 
    nume: str 
    user: str 
    cale: str 

    def e_suspect(self):
        for n in CAI_SUSPECTE:
            if n in self.cale:
                return True
        return False 

p = Proces(3120, "update.exe", "ana", r"C:\Users\ana\AppData\Local\Temp\update.exe") 
print(p.pid, p.nume) 
print(p)
print(p.e_suspect()) 


# A3

SUSPECTE_ID = {4625, 1102, 7045} 

@dataclass
class Eveniment:
    id: int; nivel: str; sursa: str; cont: str; mesaj: str 

    def e_suspect(self):
        if self.id in SUSPECTE_ID or self.nivel == "critical":
            return True
# A4
def procese_din_json(cale): 
    with open(cale, encoding="utf-8") as f:
        return[Proces(**d) for d in json.load(f)]
        
  

procese = procese_din_json("arsenal/windows/start/procese.json") 
print("procese:", len(procese)) 
print("suspecte:", sum(1 for p in procese if p.e_suspect()))


# B1

@dataclass 
class Inventar: 
    procese: list

    @classmethod 
    def din_json(cls, cale): 
        with open(cale, encoding="utf-8") as f: 
            return cls([Proces(**d) for d in json.load(f)])

    def __len__(self): 
        return len(self.procese)

  #B2

    def suspecte(self): 
        return [p for p in self.procese if p.e_suspect()]

    def pe_user(self):
        rezultat = {}
        for p in self.procese:
            rezultat.setdefault(p.user, []).append(p.nume)
        return rezultat



inv = Inventar.din_json("arsenal/windows/start/procese.json") 
print("procese:", len(inv))

for p in inv.suspecte(): 
    print(f"  [{p.pid}] {p.nume}  {p.cale}") 
print(inv.pe_user())


# B3
from dataclasses import asdict 

def main(): 
    import argparse 
    p = argparse.ArgumentParser() 
    p.add_argument("capturi") 
    p.add_argument("--json", action="store_true") 
    a = p.parse_args() 
    inv = Inventar.din_json(a.capturi + "/procese.json") 

    with open(a.capturi + "/evenimente.json", encoding="utf-8") as f:
        ev = [Eveniment(**d) for d in  json.load(f)]
    alarma = [e for e in ev if e.e_suspect()] 

    if a.json:
        raport = {
            "procese_suspecte":[asdict(x) for x in inv.suspecte()],
            "alarma": [asdict(x) for x in alarma],
            }
        print(json.dumps(raport))


if __name__ == "__main__":
    main()