sum = 0
min_poäng = 10
max_poäng = 0
while True:
    try:
        domare = int(input("Hur många domare?"))
    except:
        ValueError
        print("Ange mängden domare i siffror")
        break
    if domare < 3:
        print("3 domare är behövda")
    else:
        svårhetsgrad = float(input("Vad var hoppets svårhetsgrad?"))
    for i in range(1,domare + 1):
        domarpoäng = float(input(f"Vilken score fick hoppet av domare {i}?"))
        sum += domarpoäng
        min_poäng = min(min_poäng, domarpoäng)
        max_poäng = max(max_poäng, domarpoäng)
    sum = sum - min_poäng - max_poäng
    hopp_poäng = sum / (domarpoäng-2) * 3 * svårhetsgrad
    print(f'Hoppets poäng: {hopp_poäng:.3f}')