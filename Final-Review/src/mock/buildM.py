import json, sys
from mocklib import render
import mockA
man = render(mockA.e, "/home/user/STAT2101/Final-Review", "06-Mock-A")
try:
    import mockB; man += render(mockB.e, "/home/user/STAT2101/Final-Review", "07-Mock-B")
except ImportError: pass
json.dump(man, open("manifestM.json", "w"), ensure_ascii=False, indent=1); print(len(man))
