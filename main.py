########################################################
# KIEFRAME                                             #
# THIS PROJECT IS FREE UNDER THE GPLP-3.0 LICENSE      #
# LEARN MORE ABOUT IT AT https://fsf.org               #
# KIEFRAME MADE BY AP3 - https://thethreedev.github.io #
########################################################

import customtkinter as ctk

app = ctk.CTk()
app.title("Welcome to Kieframe")
app.geometry("700x560")

welcomeLabelEntry = ctk.CTkLabel(
    app,
    text="Welcome To Kieframe!",
    font=("Verdana", 20),
)
welcomeLabelEntry.place(relx=0.5, rely=0.4, anchor="center")

welcomeExplanationText = ctk.CTkLabel(
    app,
    text="Kieframe is an open-source tweening software,\nthat lets you create freely, with no paywalls and restrictions!",
    font=("Verdana", 17),
    justify="center",
)
welcomeExplanationText.place(relx=0.5, rely=0.5, anchor="center")

app.mainloop()
