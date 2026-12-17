import tkinter as tk
from tkinter import messagebox

# kolory - baby pink / pudrowy roz
KOLOR_TLO = "#f7c6d9"        # jasny pudrowy roz - tlo okna
KOLOR_TLO_PANEL = "#f4a9c6"  # troche ciemniejszy roz - przyciski/pola
KOLOR_AKCENT = "#e685ac"     # mocniejszy roz - przycisk glowny
KOLOR_TEKST = "white"
KOLOR_WYNIK = "white"

# opisy kategorii BMI wg klasyfikacji WHO (Swiatowa Organizacja Zdrowia)
# zrodlo: standardowa klasyfikacja WHO dla osob dorosłych
kategorie_bmi = [
    (0, 16.0, "Wygłodzenie 😰", "Bardzo niska masa ciała, silnie zagrażająca zdrowiu. Zalecana pilna konsultacja lekarska."),
    (16.0, 17.0, "Wychudzenie 😟", "Wyraźna niedowaga, warto skonsultować się z lekarzem lub dietetykiem."),
    (17.0, 18.5, "Niedowaga 🥺", "Masa ciała poniżej normy - dobrze byłoby zwiększyć spożycie kalorii."),
    (18.5, 25.0, "Waga prawidłowa 🌸💖", "Brawo! Twoja masa ciała mieści się w zakresie uznawanym za prawidłowy. Jesteś cudowna/cudowny! ✨"),
    (25.0, 30.0, "Nadwaga 🙂", "Masa ciała powyżej normy - warto pomyśleć o zdrowszej diecie i ruchu."),
    (30.0, 35.0, "Otyłość I stopnia 💦", "Otyłość - zalecana konsultacja lekarska i zmiana stylu życia."),
    (35.0, 40.0, "Otyłość II stopnia 💦", "Otyłość znacznego stopnia - zalecana konsultacja lekarska."),
    (40.0, 999.0, "Otyłość III stopnia 💦", "Otyłość skrajna - konieczna konsultacja lekarska."),
]


def opisz_bmi(bmi):
    for dolna, gorna, nazwa, opis in kategorie_bmi:
        if dolna <= bmi < gorna:
            return nazwa, opis
    return "Nieznane", ""


def oblicz_bmi(waga_kg, wzrost_cm):
    wzrost_m = wzrost_cm / 100
    return waga_kg / (wzrost_m ** 2)


def pokaz_formularz():
    for widget in okno.winfo_children():
        widget.destroy()

    tk.Label(okno, text="✨ 🌸 ✨", font=("Segoe UI Emoji", 14),
             bg=KOLOR_TLO, fg=KOLOR_TEKST).pack(pady=(15, 0))

    tk.Label(okno, text="🎀 Kalkulator BMI 🎀", font=("Arial", 20, "bold"),
             bg=KOLOR_TLO, fg=KOLOR_TEKST).pack(pady=(0, 2))

    tk.Label(okno, text="੨ৎ・ᥫ᭡ ·˚ 🐰💕", font=("Segoe UI Emoji", 12),
             bg=KOLOR_TLO, fg=KOLOR_TEKST).pack(pady=(0, 12))

    tk.Label(okno, text="🧸 Podaj swoje dane 🧸", font=("Arial", 11, "bold"),
             bg=KOLOR_TLO, fg=KOLOR_TEKST).pack(pady=(0, 10))

    ramka = tk.Frame(okno, bg=KOLOR_TLO)
    ramka.pack(pady=5)

    tk.Label(ramka, text="🎂 Wiek (lata):", font=("Arial", 11),
             bg=KOLOR_TLO, fg=KOLOR_TEKST, width=14, anchor="w").grid(row=0, column=0, pady=6)
    pole_wiek = tk.Entry(ramka, font=("Arial", 12), width=10, bg=KOLOR_TLO_PANEL,
                          fg="white", insertbackground="white", relief="flat", bd=5)
    pole_wiek.grid(row=0, column=1, pady=6)

    tk.Label(ramka, text="⚖️ Waga (kg):", font=("Arial", 11),
             bg=KOLOR_TLO, fg=KOLOR_TEKST, width=14, anchor="w").grid(row=1, column=0, pady=6)
    pole_waga = tk.Entry(ramka, font=("Arial", 12), width=10, bg=KOLOR_TLO_PANEL,
                          fg="white", insertbackground="white", relief="flat", bd=5)
    pole_waga.grid(row=1, column=1, pady=6)

    tk.Label(ramka, text="📏 Wzrost (cm):", font=("Arial", 11),
             bg=KOLOR_TLO, fg=KOLOR_TEKST, width=14, anchor="w").grid(row=2, column=0, pady=6)
    pole_wzrost = tk.Entry(ramka, font=("Arial", 12), width=10, bg=KOLOR_TLO_PANEL,
                            fg="white", insertbackground="white", relief="flat", bd=5)
    pole_wzrost.grid(row=2, column=1, pady=6)

    lbl_wynik = tk.Label(okno, text="", font=("Arial", 14, "bold"),
                          bg=KOLOR_TLO, fg=KOLOR_WYNIK, justify="center")
    lbl_wynik.pack(pady=(15, 2))

    lbl_opis = tk.Label(okno, text="", font=("Arial", 10), wraplength=380,
                         bg=KOLOR_TLO, fg=KOLOR_TEKST, justify="center")
    lbl_opis.pack(pady=(0, 10))

    def kliknij_oblicz():
        tekst_wiek = pole_wiek.get().strip()
        tekst_waga = pole_waga.get().strip().replace(",", ".")
        tekst_wzrost = pole_wzrost.get().strip().replace(",", ".")

        if tekst_wiek == "" or tekst_waga == "" or tekst_wzrost == "":
            messagebox.showerror("Ups! 🥺", "Uzupełnij wszystkie pola: wiek, wagę i wzrost. 💗")
            return

        try:
            wiek = int(float(tekst_wiek))
            waga = float(tekst_waga)
            wzrost = float(tekst_wzrost)
        except ValueError:
            messagebox.showerror("Ups! 🥺", "Wpisz poprawne liczby. 💗")
            return

        if wiek <= 0 or waga <= 0 or wzrost <= 0:
            messagebox.showerror("Ups! 🥺", "Wartości muszą być większe od zera. 💗")
            return

        bmi = oblicz_bmi(waga, wzrost)
        nazwa, opis = opisz_bmi(bmi)

        lbl_wynik.config(text=f"🎀 Twoje BMI: {bmi:.1f} 🎀\n{nazwa}")
        lbl_opis.config(text=opis + "\n\n🧸 (Wynik ma charakter poglądowy i nie zastępuje konsultacji lekarskiej.) 🧸")

    tk.Button(okno, text="💗 Oblicz BMI 💗", font=("Arial", 12, "bold"),
              command=kliknij_oblicz, bg=KOLOR_AKCENT, fg="white",
              relief="flat", pady=6, width=18).pack(pady=10)

    tk.Label(okno, text="( ˶ˆ ᗜ ˆ˵ ) ✧˖°", font=("Segoe UI Emoji", 12),
             bg=KOLOR_TLO, fg=KOLOR_TEKST).pack(pady=(5, 10))


okno = tk.Tk()
okno.title("🎀 Kalkulator BMI 🎀")
okno.geometry("480x600")
okno.resizable(False, False)
okno.configure(bg=KOLOR_TLO)

pokaz_formularz()

okno.mainloop()
