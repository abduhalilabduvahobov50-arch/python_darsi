jami = 0
sanoq = 0

while True:
	son = int(input("Son kiriting: "))

	if son == 0:
		break

	jami += son
	sanoq += 1

print("Yig'indi:", jami)
print("Kiritilgan sonlar soni:", sanoq)