########################################################
# KIEFRAME                                             #
# THIS PROJECT IS FREE UNDER THE GPLP-3.0 LICENSE      #
# LEARN MORE ABOUT IT AT https://fsf.org               #
# KIEFRAME MADE BY AP3 - https://thethreedev.github.io #
########################################################

import customtkinter as ctk
from projects import show_projects

def show_welcome(app):
    welcome_label = ctk.CTkLabel(
        app,
        text="Welcome to Kieframe!",
        font=("Verdana", 20),
    )
    welcome_label.place(relx=0.5, rely=0.4, anchor="center")

    explanation = ctk.CTkLabel(
        app,
        text="Kieframe is open-source tweening software, \n that gives you creative freedom with no restrictions!",
        font=("Verdana", 17),
        justify="center",
    )
    explanation.place(relx=0.5, rely=0.5, anchor="center")

    continue_button = ctk.CTkButton(
        app,
        text="Continue",
        command=lambda: show_projects(app),
    )
    continue_button.place(relx=0.5, rely=0.65, anchor="center")
