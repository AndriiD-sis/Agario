from customtkinter import *
from PIL import Image, ImageTk, ImageSequence

set_appearance_mode("dark")
font = ('Comic Sans MS', 20, 'bold')

class ConnectWindow(CTk):
   def __init__(self):
       super().__init__()

       self.name = None
       self.host = None
       self.port = None
       self.solo = False

       self.title('Agario Launcher')
       self.geometry('300x400')

       CTkLabel(self, text='Connect to server:', font=font).pack(pady=15, padx=20, anchor='w')
       self.bg_gif = Image.open("2MdY.gif")
       self.bg_frames = [ImageTk.PhotoImage(frame.copy().resize((300, 400)))
                         for frame in ImageSequence.Iterator(self.bg_gif)]
       self.bg_index = 0
       self.bg_label = CTkLabel(self, text="")
       self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)
       self.animate_bg()

       self.name_entry = CTkEntry(self, placeholder_text='Введіть ім`я: ', font=font, height=50, corner_radius=0)
       self.name_entry.pack(padx=20, anchor='w', fill='x')

       self.host_entry = CTkEntry(self, placeholder_text='Введіть хост: ', font=font, height=50, corner_radius=0)
       self.host_entry.pack(padx=20, pady=15, anchor='w', fill='x')

       self.port_entry = CTkEntry(self, placeholder_text='Введіть порт сервера: ', font=font, height=50, corner_radius=0)
       self.port_entry.pack(padx=20, anchor='w', fill='x')

       CTkButton(self, text='Приєднатися', font=font, command=self.open_game, height=50, corner_radius=0).pack(pady=15, padx=20, fill='x')
       CTkButton(self, text='Грати самому', font=font, command=self.play_solo, height=45, corner_radius=0).pack(pady=0, padx=20, fill='x')

   def open_game(self):
       self.name = self.name_entry.get()
       self.host = self.host_entry.get()
       self.port = int(self.port_entry.get())
       self.destroy()

   def play_solo(self):
       self.solo = True
       self.destroy()

   def animate_bg(self):
       self.bg_label.configure(image=self.bg_frames[self.bg_index])
       self.bg_index = (self.bg_index + 1) % len(self.bg_frames)
       self.after(60, self.animate_bg)