import tkinter as tk
import requests
root = tk.Tk() #Hauptfenster
def berechnen():
    preis = preis_entry.get()
    slots = slots_entry.get()
    minuten = min_entry.get()
    preis = float(preis)
    slots = int(slots)
    if slots <= 0:
        solve_label.config(text="Inventarplätze können nicht unter 0 sein")
        return
    minuten = float(minuten)
    if minuten <= 0:
        solve_label.config(text="Minuten müssen größer als 0 sein")
        return
    gp_pro_inventar = preis*slots
    inv_pro_stunde = 60/minuten
    gp_pro_stunde = gp_pro_inventar*inv_pro_stunde
    solve_label.config(text=f"Du machst {gp_pro_stunde:.0f} GP pro Stunde")
def preis_holen():
    item_id= "532"
    try:
        solve_label.config(text = "Preis wurde geholt!")
        preis_entry.delete(0, tk.END)
        url = "https://prices.runescape.wiki/api/v1/osrs/latest"
        response = requests.get(
            url, headers={"User-Agent": "OSRS Big Bones Rechner"},timeout=10)
        response.raise_for_status()
        data = response.json()
        preis_von_api=data["data"][item_id]["high"]
        preis_entry.insert(0, str(preis_von_api))
    except:
        solve_label.config(text="Server nicht erreichbar")
überschrift=tk.Label (root, text="OSRS Big Bones Rechner", font=("times", 25, "bold", "italic"))
überschrift.pack()
root.title("OSRS Big Bones Rechner")
imagelogo = tk.PhotoImage(file="OSRS_Logo.png")
label = tk.Label(root, image=imagelogo)
label.pack()
preis_label = tk.Label(root, text="Preis pro Big Bone:")
preis_label.pack()
preis_entry = tk.Entry(root)
preis_entry.pack()
slots_label = tk.Label(root, text="Freie Inventar-Slots:")
slots_label.pack()
slots_entry = tk.Entry(root)
slots_entry.pack()
min_label = tk.Label(root, text="Minuten für Full Inventar")
min_label.pack()
min_entry = tk.Entry(root)
min_entry.pack()
calc_label = tk.Label(root, text="Hier berechnung Starten")
calc_label.pack()
calc_button = tk.Button(root, text="Berechne", command=berechnen)
calc_button.pack()
preis_button = tk.Button(root, text = "Hole den Preis", command=preis_holen)
preis_button.pack()
solve_label = tk.Label(root, text="Ergebnis erscheint hier")
solve_label.pack()
root.geometry("1280x720")
root.mainloop()
