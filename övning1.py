import math

Dagens = int(input("Vad har bilen för mätarinställning idag? "))
År_sedan = int(input("vad var mätarinställningen för ett år sedan? "))
förbrukning_bensin = float(input("hur mycket bensin har du använt? "))
Mil_körda = Dagens - År_sedan
Bensin_förbrukning = förbrukning_bensin/Mil_körda

print(f"du har kört", Mil_körda,"i år")
print(f"och bilen förbrukade", Bensin_förbrukning,"per mil")