n = str(input("Masukkan metode (+ , - , * , /) : "))
angka1 = int(input("Masukkan angka pertama : "))
angka2 = int(input("Masukkan angka kedua : "))

if n == "+":
    total = angka1 + angka2
    print (total)
elif n == "-":
    total = angka1 - angka2
    print (total)
elif n == "*":
    total = angka1 * angka2
    print (total)
elif n == "/":
    total = angka1 / angka2
    print (total)