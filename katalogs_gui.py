import tkinter as tk
from tkinter import messagebox, ttk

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

# --- KRĀSU PALETE ---
BG_KRAASA = "#1e1e2e"
KARTES_KRAASA = "#2a2a3c"
TEKSTA_KRAASA = "#cdd6f4"
AKCENTS_ZILS = "#89b4fa"
AKCENTS_DZELTENS = "#f9e2af"  # Rediģēšanas pogai
AKCENTS_ZALS = "#a6e3a1"  # Saglabāšanas pogai
AKCENTS_SARKANS = "#f38ba8"
POGAS_TEKSTS = "#11111b"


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
        ikona = "🎬" if ieraksts["tips"] == "Filma" else "🎮"
        teksts = f" {ikona} {ieraksts['nosaukums']}  |  {ieraksts['zanrs']}  |  {ieraksts['vertejums']}/10  ({ieraksts['statuss']})"
        saraksta_logs.insert(tk.END, teksts)


def pievienot_ierakstu():
    n = ievade_nosaukums.get().strip()
    t = tips_var.get()
    z = ievade_zanrs.get().strip()
    v_teksts = ievade_vertejums.get().strip()
    s = statuss_var.get()

    if not n or not z or v_teksts == "":
        messagebox.showwarning(
            "Kļūda", "Lūdzu, aizpildi visus laukus (Nosaukums, Žanrs, Vērtējums)!"
        )
        return

    katalogs.append({
        "nosaukums": n,
        "tips": t,
        "zanrs": z,
        "vertejums": int(v_teksts),
        "statuss": s,
    })

    ievade_nosaukums.delete(0, tk.END)
    tips_var.set("Filma")
    ievade_zanrs.delete(0, tk.END)
    ievade_vertejums.delete(0, tk.END)
    statuss_var.set("Pabeigts")
    atjaunot_sarakstu()


def dzest_izveleto():
    iezimetais = saraksta_logs.curselection()
    if not iezimetais:
        messagebox.showwarning(
            "Uzmanību", "Vispirms noklikšķini uz kāda ieraksta sarakstā!"
        )
        return

    indekss = iezimetais[0]
    nosaukums = katalogs[indekss]["nosaukums"]

    if messagebox.askyesno(
        "Apstiprinājums", f"Vai tiešām vēlies izdzēst '{nosaukums}'?"
    ):
        katalogs.pop(indekss)
        atjaunot_sarakstu()


# --- JAUNĀ REDIĢĒŠANAS FUNKCIJA ---
def rediget_izveleto(event=None):
    iezimetais = saraksta_logs.curselection()
    if not iezimetais:
        messagebox.showwarning(
            "Uzmanību", "Vispirms noklikšķini uz kāda ieraksta sarakstā!"
        )
        return

    indekss = iezimetais[0]
    esosais = katalogs[indekss]

    # Atveram jaunu uznirstošo logu rediģēšanai
    red_logs = tk.Toplevel(logs)
    red_logs.title(f"Rediģēt: {esosais['nosaukums']}")
    red_logs.geometry("420x320")
    red_logs.configure(bg=BG_KRAASA)
    red_logs.resizable(False, False)
    red_logs.grab_set()  # Bloķē galveno logu, kamēr rediģēšanas logs ir atvērts

    ramis = tk.Frame(red_logs, bg=KARTES_KRAASA, padx=20, pady=15)
    ramis.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)

    # 1. Nosaukums
    tk.Label(ramis, text="Nosaukums:", **etiketes_stils).grid(
        row=0, column=0, sticky="w", pady=6
    )
    red_nosaukums = tk.Entry(ramis, width=28, **ievades_stils)
    red_nosaukums.insert(0, esosais["nosaukums"])
    red_nosaukums.grid(row=0, column=1, sticky="ew", padx=(10, 0), pady=6, ipady=4)

    # 2. Tips
    tk.Label(ramis, text="Tips:", **etiketes_stils).grid(
        row=1, column=0, sticky="w", pady=6
    )
    red_tips_var = tk.StringVar(value=esosais["tips"])
    ttk.Combobox(
        ramis,
        textvariable=red_tips_var,
        values=["Filma", "Spēle"],
        state="readonly",
        font=("Segoe UI", 10),
    ).grid(row=1, column=1, sticky="ew", padx=(10, 0), pady=6, ipady=2)

    # 3. Žanrs
    tk.Label(ramis, text="Žanrs:", **etiketes_stils).grid(
        row=2, column=0, sticky="w", pady=6
    )
    red_zanrs = tk.Entry(ramis, width=28, **ievades_stils)
    red_zanrs.insert(0, esosais["zanrs"])
    red_zanrs.grid(row=2, column=1, sticky="ew", padx=(10, 0), pady=6, ipady=4)

    # 4. Vērtējums
    tk.Label(ramis, text="Vērtējums (0-10):", **etiketes_stils).grid(
        row=3, column=0, sticky="w", pady=6
    )
    red_vertejums = tk.Entry(
        ramis,
        width=28,
        validate="key",
        validatecommand=parbaudes_komanda,
        **ievades_stils,
    )
    red_vertejums.insert(0, str(esosais["vertejums"]))
    red_vertejums.grid(row=3, column=1, sticky="ew", padx=(10, 0), pady=6, ipady=4)

    # 5. Statuss
    tk.Label(ramis, text="Statuss:", **etiketes_stils).grid(
        row=4, column=0, sticky="w", pady=6
    )
    red_statuss_var = tk.StringVar(value=esosais["statuss"])
    ttk.Combobox(
        ramis,
        textvariable=red_statuss_var,
        values=["Pabeigts", "Plānots", "Procesā"],
        state="readonly",
        font=("Segoe UI", 10),
    ).grid(row=4, column=1, sticky="ew", padx=(10, 0), pady=6, ipady=2)

    ramis.columnconfigure(1, weight=1)

    def saglabat_izmainas():
        n = red_nosaukums.get().strip()
        z = red_zanrs.get().strip()
        v_teksts = red_vertejums.get().strip()

        if not n or not z or v_teksts == "":
            messagebox.showwarning(
                "Kļūda", "Lūdzu, aizpildi visus laukus!", parent=red_logs
            )
            return

        katalogs[indekss] = {
            "nosaukums": n,
            "tips": red_tips_var.get(),
            "zanrs": z,
            "vertejums": int(v_teksts),
            "statuss": red_statuss_var.get(),
        }
        atjaunot_sarakstu()
        red_logs.destroy()

    tk.Button(
        red_logs,
        text="💾 Saglabāt izmaiņas",
        command=saglabat_izmainas,
        font=("Segoe UI", 10, "bold"),
        bg=AKCENTS_ZALS,
        fg=POGAS_TEKSTS,
        relief="flat",
        padx=15,
        pady=8,
        cursor="hand2",
    ).pack(pady=(0, 15))


logs = tk.Tk()
logs.title("Filmu un spēļu katalogs v1.0")
logs.geometry("560x560")
logs.configure(bg=BG_KRAASA)
logs.resizable(False, False)

parbaudes_komanda = (logs.register(parbaudit_vertejumu), "%P")

virsraksts = tk.Label(
    logs,
    text="🍿 Mans Filmu & Spēļu Katalogs",
    font=("Segoe UI", 16, "bold"),
    bg=BG_KRAASA,
    fg=AKCENTS_ZILS,
)
virsraksts.pack(pady=(15, 10))

saraksta_ramis = tk.Frame(logs, bg=BG_KRAASA)
saraksta_ramis.pack(padx=20, pady=5, fill=tk.X)

ritjosla = tk.Scrollbar(saraksta_ramis)
ritjosla.pack(side=tk.RIGHT, fill=tk.Y)

saraksta_logs = tk.Listbox(
    saraksta_ramis,
    height=9,
    font=("Segoe UI", 10),
    bg=KARTES_KRAASA,
    fg=TEKSTA_KRAASA,
    selectbackground=AKCENTS_ZILS,
    selectforeground=POGAS_TEKSTS,
    borderwidth=0,
    highlightthickness=1,
    highlightbackground="#45475a",
    activestyle="none",
    yscrollcommand=ritjosla.set,
)
saraksta_logs.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
ritjosla.config(command=saraksta_logs.yview)

# Dubultklikšķis uz rindas arī atver rediģēšanu
saraksta_logs.bind("<Double-Button-1>", rediget_izveleto)

ievades_ramis = tk.Frame(logs, bg=KARTES_KRAASA, padx=20, pady=15)
ievades_ramis.pack(padx=20, pady=15, fill=tk.X)

# --- STILS AR TUMŠU TEKSTU IZVĒLNĒM ---
stils = ttk.Style()
stils.theme_use("clam")
stils.configure(
    "TCombobox",
    fieldbackground="#cdd6f4",
    background=AKCENTS_ZILS,
    foreground="#11111b",
    arrowcolor="#11111b",
)

stils.map(
    "TCombobox",
    fieldbackground=[("readonly", "#cdd6f4")],
    foreground=[("readonly", "#11111b")],
    selectbackground=[("readonly", "#cdd6f4")],
    selectforeground=[("readonly", "#11111b")],
)

logs.option_add("*TCombobox*Listbox.background", "#cdd6f4")
logs.option_add("*TCombobox*Listbox.foreground", "#11111b")
logs.option_add("*TCombobox*Listbox.selectBackground", AKCENTS_ZILS)
logs.option_add("*TCombobox*Listbox.selectForeground", "#11111b")

etiketes_stils = {
    "bg": KARTES_KRAASA,
    "fg": TEKSTA_KRAASA,
    "font": ("Segoe UI", 10, "bold"),
}
ievades_stils = {
    "bg": BG_KRAASA,
    "fg": TEKSTA_KRAASA,
    "insertbackground": TEKSTA_KRAASA,
    "font": ("Segoe UI", 10),
    "relief": "flat",
    "highlightthickness": 1,
    "highlightbackground": "#45475a",
}

tk.Label(ievades_ramis, text="Nosaukums:", **etiketes_stils).grid(
    row=0, column=0, sticky="w", pady=6
)
ievade_nosaukums = tk.Entry(ievades_ramis, width=32, **ievades_stils)
ievade_nosaukums.grid(row=0, column=1, sticky="ew", padx=(10, 0), pady=6, ipady=4)

tk.Label(ievades_ramis, text="Tips:", **etiketes_stils).grid(
    row=1, column=0, sticky="w", pady=6
)
tips_var = tk.StringVar(value="Filma")
izvelne_tips = ttk.Combobox(
    ievades_ramis,
    textvariable=tips_var,
    values=["Filma", "Spēle"],
    state="readonly",
    font=("Segoe UI", 10),
)
izvelne_tips.grid(row=1, column=1, sticky="ew", padx=(10, 0), pady=6, ipady=2)

tk.Label(ievades_ramis, text="Žanrs:", **etiketes_stils).grid(
    row=2, column=0, sticky="w", pady=6
)
ievade_zanrs = tk.Entry(ievades_ramis, width=32, **ievades_stils)
ievade_zanrs.grid(row=2, column=1, sticky="ew", padx=(10, 0), pady=6, ipady=4)

tk.Label(ievades_ramis, text="Vērtējums (0-10):", **etiketes_stils).grid(
    row=3, column=0, sticky="w", pady=6
)
ievade_vertejums = tk.Entry(
    ievades_ramis,
    width=32,
    validate="key",
    validatecommand=parbaudes_komanda,
    **ievades_stils,
)
ievade_vertejums.grid(row=3, column=1, sticky="ew", padx=(10, 0), pady=6, ipady=4)

tk.Label(ievades_ramis, text="Statuss:", **etiketes_stils).grid(
    row=4, column=0, sticky="w", pady=6
)
statuss_var = tk.StringVar(value="Pabeigts")
izvelne_statuss = ttk.Combobox(
    ievades_ramis,
    textvariable=statuss_var,
    values=["Pabeigts", "Plānots", "Procesā"],
    state="readonly",
    font=("Segoe UI", 10),
)
izvelne_statuss.grid(row=4, column=1, sticky="ew", padx=(10, 0), pady=6, ipady=2)

ievades_ramis.columnconfigure(1, weight=1)

# --- POGAS ---
pogu_ramis = tk.Frame(logs, bg=BG_KRAASA)
pogu_ramis.pack(pady=5)

poga_pievienot = tk.Button(
    pogu_ramis,
    text="➕ Pievienot",
    command=pievienot_ierakstu,
    font=("Segoe UI", 10, "bold"),
    bg=AKCENTS_ZILS,
    fg=POGAS_TEKSTS,
    activebackground="#b4befe",
    relief="flat",
    padx=14,
    pady=8,
    cursor="hand2",
)
poga_pievienot.pack(side=tk.LEFT, padx=8)

# --- JAUNĀ REDIĢĒŠANAS POGA ---
poga_rediget = tk.Button(
    pogu_ramis,
    text="✏️ Rediģēt",
    command=rediget_izveleto,
    font=("Segoe UI", 10, "bold"),
    bg=AKCENTS_DZELTENS,
    fg=POGAS_TEKSTS,
    activebackground="#f5c2e7",
    relief="flat",
    padx=14,
    pady=8,
    cursor="hand2",
)
poga_rediget.pack(side=tk.LEFT, padx=8)

poga_dzest = tk.Button(
    pogu_ramis,
    text="🗑️ Dzēst",
    command=dzest_izveleto,
    font=("Segoe UI", 10, "bold"),
    bg=AKCENTS_SARKANS,
    fg=POGAS_TEKSTS,
    activebackground="#eba0ac",
    relief="flat",
    padx=14,
    pady=8,
    cursor="hand2",
)
poga_dzest.pack(side=tk.LEFT, padx=8)

atjaunot_sarakstu()
logs.mainloop()