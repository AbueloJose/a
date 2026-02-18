import customtkinter as ctk
from data.database import DatabaseConnection
from views.main_window import MainWindow

if __name__ == "__main__":

    db = DatabaseConnection()
    db.init_db()

    ctk.set_appearance_mode("Dark")
    app = MainWindow()
    app.mainloop()