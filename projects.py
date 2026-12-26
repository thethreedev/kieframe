###########################################
# KIEFRAME                                #
# AN OPEN-SOURCE TWEENING SOFTWARE BY AP3 #
# DO NOT USE THIS CODE WITHOUT CREDIT     #
# FREE USE OF THIS CODE IS ALLOWED        #
###########################################

import customtkinter as ctk

def show_projects(app):
    for widget in app.winfo_children():
        widget.destroy()

    app.title("Kieframe | Projects")

    next_label = ctk.CTkLabel(app, text="Next window")
    next_label.place(relx=0.5, rely=0.5, anchor="center")
