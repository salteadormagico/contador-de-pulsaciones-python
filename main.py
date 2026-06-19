from tkinter import *

count = 0

def click():
	global count
	count+=1
	label.config(text=count)
ventana = Tk()
button = Button(ventana, text = "Pulsame")
button.config(command=click)
button.config(font=('Ink Free',50,'bold'))
button.config(bg='#ff6200')
button.config(fg='#fffb1f')
button.config(activebackground='#FF0000')
button.config(activeforeground='#fffb1f')
image = PhotoImage(file='1f446.png')
button.config(image=image)
button.config(compound='bottom')
label = Label(ventana,text=count)
label.config(font=('Monospace',50))
label.pack()
button.pack()
ventana.mainloop()