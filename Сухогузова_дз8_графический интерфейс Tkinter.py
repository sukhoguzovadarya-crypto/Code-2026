from tkinter import *

#задача 1 
window=Tk()
window.title("Счетчик кликов")
window.geometry("600x200")

clicks=0
def click():
    global clicks
    clicks=clicks+1
    label.config(text=f"Количество кликов: {clicks}") 

button=Button(text="Нажми на меня", command=click)
button.place(x=250,y=20, width=100, height=25)

label=Label(text=f"Количество кликов: {clicks} ") 
label.place(x=50, y=50, width=200, height=25)

#задача 2 

window2=Tk() #я не поняла, как по-другому делать 2 задачи в одной программе, если не задавать разные переменные 
window2.title("Конвертер температур")
window2.geometry("600x300")

def perevod():
    c=float(c_box.get()) #чтобы превращалось в число
    f=c*9/5+32
    label2.config(text=f"Температура по Фаренгейту: {f}")

label1=Label(window2,text="Введите температуру в градусах Цельсия: ")
label1.place(x=50, y=20, width=300, height=25)

c_box=Entry(window2)
c_box.place(x=320, y=20,width=100, height=25)
c_box.focus()

button1=Button(window2,text="Перевести", command=perevod)
button1.place(x=250,y=60, width=100, height=25)

label2=Label(window2,text="Температура по Фаренгейту: ")
label2.place(x=20, y=90, width=300, height=25)



window.mainloop()

