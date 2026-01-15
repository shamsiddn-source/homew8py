from datetime import date

s = input("Tug'ilgan sana (YYYY-MM-DD): ")
yil, oy, kun = map(int, s.split("-"))

tugilgan = date(yil, oy, kun)
bugun = date.today()

print(f"{(bugun - tugilgan).days} kun o'tdi")
