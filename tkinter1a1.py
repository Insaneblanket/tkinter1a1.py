from tkinter import *

window = Tk()
window.title('Tkinter activity one')
window.geometry('400x200')

greeting = Label(text='Hello!, User',fg='black',bg='white',)
button = Label(text='Click me!',fg='white',bg='black')
entry = Label(text='',fg='yellow',bg='blue',width=50)
greeting.pack()
button.pack()
entry.pack()

frame = Frame(master=window,relief=RAISED,borderwidth=5)
frame.pack()
label = Label(master=frame,text='sample frame')
label.pack()

textbox = Text(fg='green',bg='yellow')
textbox.pack()

window.mainloop()


