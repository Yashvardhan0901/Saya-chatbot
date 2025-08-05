from tkinter import *

root=Tk()

root.geometry('500x600+550+100')
root.title('Chatbot')
root.config(bg='dark blue')

logoPic = PhotoImage(file='chatbot.png')

logoPicLabel = Label(root,image=logoPic)
logoPicLabel.pack(pady=8)

centerFrame=Frame(root)
centerFrame.pack() 

scrollbar=Scrollbar(centerFrame)
scrollbar.pack(side=RIGHT)

textarea=Text(centerFrame,font=('times new roman',20,'bold'),height=10,yscrollcommand=scrollbar.set,wrap='word')
textarea.pack(side=LEFT)
scrollbar.config(command=textarea.yview)

questionField=Entry(root,font=('arial',20,'bold')) 
questionField.pack(pady=15,fill='x')

askPic = PhotoImage(file='send.png')

askButton=Button(root,image=askPic)
askButton.pack()


root.mainloop()