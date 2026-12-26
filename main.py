###########################################
# KIEFRAME                                #
# AN OPEN-SOURCE TWEENING SOFTWARE BY AP3 #
# DO NOT USE THIS CODE WITHOUT CREDIT     #
# FREE USE OF THIS CODE IS ALLOWED        #
###########################################

import customtkinter as ctk

app = ctk.CTk()
app.title("Welcome to Kieframe")
app.geometry("700x560")
app.grid_columnconfigure(0, weight=1)

welcomeLabelEntry = ctk.CTkLabel(app, text="Welcome To Kieframe!", font=("Verdana", 20))
welcomeLabelEntry.pack(padx=10, pady=30)

welcomeExplanationText = ctk.CTkLabel(app, text="Kieframe is an open-source tweening software, \n that lets you create freely, with no paywalls and restrictions!", font=("Verdana", 17))
welcomeExplanationText.pack(padx=10, pady=20)
app.mainloop()
