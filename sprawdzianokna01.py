import tkinter as tk
root = tk.Tk()
root.geometry("600x600")
root.configure(bg="#ecf0f1")
root.grid_rowconfigure(0, weight=1)
root.grid_columnconfigure(0, weight=1)
root.title("Sprawdzian - zaawansowany uklad grid")


tytul = tk.Label(root, text="Panel konfiguracji systemu Grid")
tytul.configure(pady=10 , padx=10 ,bg="#2c3e50")




btn_menu = tk.Button(root, text="Menu Boczne (rowspan=2)")
btn_menu.configure(bg="#16a085", fg="white")
btn_menu.grid(row=0, column=0, rowspan=2, padx=10, pady=10)

btn_zatwierdz = tk.Button(root, text="Zatwierdz")
btn_zatwierdz.configure(bg="#27ae60", fg="white",padx=10, pady=10, justify="left")
btn_zatwierdz.grid(row=2, column=1)

btn_wyczysc = tk.Button(root, text="Wyczysc")
btn_wyczysc.configure(bg="#d35400",fg="white",padx=10,pady=10, justify="center")
btn_wyczysc.grid(row=2, column=2)

btn_wyjdz = tk.Button(root, text="Wyjdz")
btn_wyjdz.configure(bg="#c0392b",fg="white", padx=10, pady=10, justify="right")
btn_wyjdz.grid(row=2, column=3)
root.mainloop()






# Tło okna (root)
# #ecf0f1
# Jasnoszary / Blady szaro-niebieski
# Nagłówek (naglowek)
# #2c3e50
# Ciemny grafit / Granatowy
# Menu boczne (btn_menu)
# #16a085
# Kolor morski / Turkusowy (Teal)
# Przycisk "Zatwierdź" (btn_zapisz)
# #27ae60
# Zielony
# Przycisk "Wyczyść" (btn_reset)
# #d35400
# Pomarańczowy / Rdzawy
# Przycisk "Wyjdź" (btn_wyjscie)
# #c0392b
# Czerwony
#
# Tekst na przyciskach oraz nagłówku jest biały (fg="white").