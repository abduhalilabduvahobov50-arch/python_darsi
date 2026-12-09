ball = int(input("Baho kiriting: "))
if ball < 0 or ball > 100:
    print("Notogri ball")
elif ball >= 90:
    print("5 bahoga loyiq, a'lo!")
elif ball >= 70:
    print("4 bahoga loyiq, yaxshi!")
elif ball >= 50:
    print("3 bahoga loyiq, qoniqarli")
else:
    print("Salomaat!")