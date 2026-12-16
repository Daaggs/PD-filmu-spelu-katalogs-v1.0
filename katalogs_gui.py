# Filmu un spēļu katalogs v0.1 (B variants - Tkinter)
import tkinter as tk
from tkinter import messagebox

katalogs = [
    {
        "nosaukums": "Interstellar",
        "tips": "Filma",
        "zanrs": "Sci-Fi",
        "vertejums": 9,
        "statuss": "Pabeigts",
    },
    {
        "nosaukums": "The Witcher 3",
        "tips": "Spēle",
        "zanrs": "RPG",
        "vertejums": 10,
        "statuss": "Pabeigts",
    },
    {
        "nosaukums": "Dune: Part Two",
        "tips": "Filma",
        "zanrs": "Sci-Fi",
        "vertejums": 0,
        "statuss": "Plānots",
    },
    {
        "nosaukums": "Minecraft",
        "tips": "Spēle",
        "zanrs": "Sandbox",
        "vertejums": 8,
        "statuss": "Pabeigts",
    },
    {
        "nosaukums": "Cyberpunk",
        "tips": "Spēle",
        "zanrs": "RPG",
        "vertejums": 10,
        "statuss": "Pabeigts",
    },
]


def parbaudit_vertejumu(jauna_vertiba):
    if jauna_vertiba == "":
        return True
    if jauna_vertiba.isdigit():
        if 0 <= int(jauna_vertiba) <= 10:
            return True
    return False


def atjaunot_sarakstu():
    saraksta_logs.delete(0, tk.END)
    for ieraksts in katalogs:
        teksts = f"{ieraksts['nosaukums']} ({ieraksts['tips']}) - {ieraksts['vertejums']}/10  -  {ieraksts['statuss']}"
        saraksta_logs.insert(tk.END, teksts)


def pievienot_ierakstu():
    n = ievade_nosaukums.get()
    t = tips_var.get()
    z = ievade_zanrs.get()
    v_teksts = ievade_vertejums.get()
    s = ievade_statuss.get()

    if v_teksts == "":
        messagebox.showwarning("Kļūda", "Lūdzu, ievadi vērtējumu no 0 līdz 10!")
        return

    v = int(v_teksts)

    katalogs.append({
        "nosaukums": n,
        "tips": t,
        "zanrs": z,
        "vertejums": v,
        "statuss": s,
    })

    ievade_nosaukums.delete(0, tk.END)
    tips_var.set("Filma")
    ievade_zanrs.delete(0, tk.END)
    ievade_vertejums.delete(0, tk.END)
    ievade_statuss.delete(0, tk.END)
    atjaunot_sarakstu()


def dzest_izveleto():
    """Atrod iezīmēto rindu Listbox un pajautā apstiprinājumu pirms dzēšanas."""
    iezimetais = saraksta_logs.curselection()  # Atgriež piem. (0,) vai ()

    if not iezimetais:
        messagebox.showwarning(
            "Uzmanību", "Vispirms noklikšķini uz kāda ieraksta sarakstā!"
        )
        return

    indekss = iezimetais[0]
    nosaukums = katalogs[indekss]["nosaukums"]

    # Jā / Nē apstiprinājuma logs
    if messagebox.askyesno(
        "Apstiprinājums", f"Vai tiešām vēlies izdzēst '{nosaukums}'?"
    ):
        katalogs.pop(indekss)
        atjaunot_sarakstu()


logs = tk.Tk()
logs.title("Filmu un spēļu katalogs v0.1")
logs.geometry("450x540")  # Nedaudz palielināts augstums jaunajai pogai

parbaudes_komanda = (logs.register(parbaudit_vertejumu), "%P")

tk.Label(logs, text="Mans katalogs").pack()

saraksta_logs = tk.Listbox(logs, width=55, height=10)
saraksta_logs.pack(pady=5)

tk.Label(logs, text="Nosaukums:").pack()
ievade_nosaukums = tk.Entry(logs)
ievade_nosaukums.pack()

tk.Label(logs, text="Tips (Filma/Spēle):").pack()
tips_var = tk.StringVar(value="Filma")
izvelne = tk.OptionMenu(logs, tips_var, "Filma", "Spēle")
izvelne.pack()

tk.Label(logs, text="Žanrs:").pack()
ievade_zanrs = tk.Entry(logs)
ievade_zanrs.pack()

tk.Label(logs, text="Vērtējums (0-10):").pack()
ievade_vertejums = tk.Entry(
    logs, validate="key", validatecommand=parbaudes_komanda
)
ievade_vertejums.pack()

tk.Label(logs, text="Statuss (Pabeigts/Plānots):").pack()
ievade_statuss = tk.Entry(logs)
ievade_statuss.pack()

tk.Button(logs, text="Pievienot", command=pievienot_ierakstu).pack(pady=5)

tk.Button(logs, text="Dzēst izvēlēto", command=dzest_izveleto).pack(pady=5)

atjaunot_sarakstu()
logs.mainloop()