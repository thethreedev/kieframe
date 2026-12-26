########################################################
# KIEFRAME                                             #
# THIS PROJECT IS FREE UNDER THE GPLP-3.0 LICENSE      #
# LEARN MORE ABOUT IT AT https://fsf.org               #
# KIEFRAME MADE BY AP3 - https://thethreedev.github.io #
########################################################

import customtkinter as ctk
from welcome import show_welcome

app = ctk.CTk()
app.title("Welcome to Kieframe")
app.geometry("700x560")

show_welcome(app)

app.mainloop()
