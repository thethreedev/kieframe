########################################################
# KIEFRAME                                             #
# THIS PROJECT IS FREE UNDER THE GPLP-3.0 LICENSE      #
# LEARN MORE ABOUT IT AT https://fsf.org               #
# KIEFRAME MADE BY AP3 - https://thethreedev.github.io #
########################################################

import customtkinter as ctk

def new_project():
    print("new proj")

def show_projects(app):
    for widget in app.winfo_children():
        widget.destroy()

    app.title("Kieframe | Projects")

    next_label = ctk.CTkLabel(app, text="Projects", font=("Verdana", 16))
    next_label.place(relx=0.5, rely=0, anchor="n")

    newbutton = ctk.CTkButton(app, text="new", command="new_project")
    newbutton.place(relx=0.095, rely=0.01, anchor="n")
