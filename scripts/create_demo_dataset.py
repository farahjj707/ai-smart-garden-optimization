"""Generate a synthetic training example, not real plant advice."""
from openpyxl import Workbook
from pathlib import Path
book=Workbook()
sheet=book.active
sheet.append(["moisture", "last_watered", "plant_type", "needs_water"])
for moisture in (10,30,50,70,90):
    for last in (1,3,5,7):
        for kind in (0,1,2):
            sheet.append([moisture,last,kind,int(moisture < 50 and last >= 3)])
path=Path("demo_plants.xlsx")
book.save(path)
print(path.resolve())
