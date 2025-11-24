import turtle
e = turtle.Screen()
e.setup(width=600, height=600)
t = turtle.Turtle()
t.shape("circle")
t.color("green")
t.speed(1)
derece_str = turtle.textinput("Aci giriniz","donus acısı")
uzunluk_str = turtle.textinput("uzunluk girisi","uzunluk girin")
derece = int(derece_str)
uzunluk = int(uzunluk_str)
kenar_sayisi = 360 // derece
for _ in range(kenar_sayisi):

    turtle.forward(uzunluk)
    turtle.right(derece)

    turtle.done

e.mainloop()
