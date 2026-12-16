import tkinter as tk  # Importē Tkinter bibliotēku grafiskā loga izveidei
from tkinter import messagebox  # Importē ziņojumu logus (brīdinājumiem un kļūdām)
import json  # Importē JSON moduli datu saglabāšanai un nolasīšanai failā
import os  # Importē OS moduli, lai pārbaudītu, vai fails eksistē

FAILA_NOSAUKUMS = "katalogs.json"  # Definē faila nosaukumu, kurā glabāsies dati
aktīvais_filtrs = "Visi"  # Mainīgais, kas atceras pašreiz izvēlēto filtra pogu
redzamie_ieraksti = []  # Saraksts, kas glabā pašlaik ekrānā redzamos ierakstus (lai precīzi strādātu dzēšana/rediģēšana)

# Izveido sākotnējo sarakstu, ko izmantot, ja datu fails vēl neeksistē
sakuma_dati = [
    {"nosaukums": "Interstellar", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 9, "statuss": "Pabeigts"},
    {"nosaukums": "The Witcher 3", "tips": "Spēle", "zanrs": "RPG", "vertejums": 10, "statuss": "Pabeigts"},
    {"nosaukums": "Dune: Part Two", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 0, "statuss": "Plānots"},
    {"nosaukums": "Minecraft", "tips": "Spēle", "zanrs": "Sandbox", "vertejums": 8, "statuss": "Pabeigts"}
]

def saglabat_datus():  # Definē funkciju datu saglabāšanai failā
    try:  # Sāk kļūdu pārtveršanas bloku
        with open(FAILA_NOSAUKUMS, "w", encoding="utf-8") as fails:  # Atver failu rakstīšanas režīmā ar latviešu burtu atbalstu
            json.dump(katalogs, fails, ensure_ascii=False, indent=4)  # Ieraksta sarakstu JSON formātā ar atkāpēm
    except Exception as e:  # Ja saglabāšanas laikā rodas kļūda
        messagebox.showerror("Saglabāšanas kļūda", f"Neizdevās saglabāt datus: {e}")  # Parāda kļūdas paziņojumu

def ieladet_datus():  # Definē funkciju datu ielādei no faila
    if os.path.exists(FAILA_NOSAUKUMS) and os.path.getsize(FAILA_NOSAUKUMS) > 0:  # Pārbauda, vai fails eksistē un nav tukšs
        try:  # Sāk kļūdu pārtveršanas bloku
            with open(FAILA_NOSAUKUMS, "r", encoding="utf-8") as fails:  # Atver failu lasīšanas režīmā
                return json.load(fails)  # Nolasa un atgriež JSON datus kā Python sarakstu
        except Exception as e:  # Ja fails ir bojāts
            messagebox.showerror("Ielādes kļūda", f"Bojāts datu fails, ielādēti sākuma dati.\nKļūda: {e}")  # Parāda kļūdas logu
            return sakuma_dati.copy()  # Atgriež sākuma datu kopiju
    else:  # Ja faila vēl nav vai tas ir tukšs
        return sakuma_dati.copy()  # Atgriež sākuma datu kopiju

katalogs = ieladet_datus()  # Ielādē datus mainīgajā 'katalogs'
if not os.path.exists(FAILA_NOSAUKUMS) or os.path.getsize(FAILA_NOSAUKUMS) == 0:  # Pārbauda, vai fails jāizveido no jauna
    saglabat_datus()  # Izveido failu un saglabā tajā sākuma datus

def mainit_filtru(jaunais_filtrs):  # Definē funkciju, kas maina aktīvo filtru un iekrāso izvēlēto pogu
    global aktīvais_filtrs  # Atļauj mainīt globālo mainīgo 'aktīvais_filtrs'
    aktīvais_filtrs = jaunais_filtrs  # Uzstāda jauno filtra nosaukumu
    for nosaukums, poga in filtra_pogas.items():  # Iet cauri visām 4 filtra pogām
        if nosaukums == jaunais_filtrs:  # Ja šī ir aktīvā poga
            poga.config(bg="#3b82f6", fg="white")  # Iekrāso pogu zilu ar baltu tekstu
        else:  # Pārējām neaktīvajām pogām
            poga.config(bg="#e2e8f0", fg="#1e293b")  # Uzstāda gaiši pelēku krāsu
    atjaunot_sarakstu()  # Atjauno redzamo sarakstu ar jauno filtru

def atjaunot_sarakstu(event=None):  # Definē funkciju saraksta atjaunošanai, ņemot vērā meklēšanu un filtru
    global redzamie_ieraksti  # Atļauj atjaunināt ekrānā redzamo ierakstu sarakstu
    saraksta_logs.delete(0, tk.END)  # Izdzēš visus esošos ierakstus no saraksta loga
    redzamie_ieraksti = []  # Notīra palīgsarakstu
    mekletais_teksts = ievade_meklesana.get().strip().lower()  # Nolasa meklēšanas laukā ierakstīto tekstu mazajiem burtiem

    for ieraksts in katalogs:  # Cikls, kas pārbauda katru ierakstu katalogā
        # 1. Pārbauda, vai ieraksts atbilst izvēlētajai filtra pogai
        if aktīvais_filtrs == "Tikai filmas" and ieraksts["tips"] != "Filma":  # Ja filtrs ir filmas, bet šī ir spēle
            continue  # Izlaiž šo ierakstu
        if aktīvais_filtrs == "Tikai spēles" and ieraksts["tips"] != "Spēle":  # Ja filtrs ir spēles, bet šī ir filma
            continue  # Izlaiž šo ierakstu
        if aktīvais_filtrs == "Plānotie" and ieraksts["statuss"] != "Plānots":  # Ja filtrs ir plānotie, bet šis ir pabeigts
            continue  # Izlaiž šo ierakstu

        # 2. Pārbauda, vai meklētais teksts ir atrodams nosaukumā vai žanrā
        if mekletais_teksts:  # Ja meklēšanas lauks nav tukšs
            if mekletais_teksts not in ieraksts["nosaukums"].lower() and mekletais_teksts not in ieraksts["zanrs"].lower():  # Ja neatbilst ne nosaukumam, ne žanram
                continue  # Izlaiž šo ierakstu

        redzamie_ieraksti.append(ieraksts)  # Pievieno derīgo ierakstu redzamo ierakstu sarakstam
        teksts = f"{ieraksts['nosaukums']} ({ieraksts['tips']} | {ieraksts['zanrs']}) — {ieraksts['vertejums']}/10 [{ieraksts['statuss']}]"  # Noformē rindiņas tekstu
        saraksta_logs.insert(tk.END, teksts)  # Ievieto noformēto tekstu saraksta logā

def pievienot_ierakstu():  # Definē funkciju jauna ieraksta pievienošanai
    n = ievade_nosaukums.get().strip()  # Nolasa nosaukumu un noņem liekās atstarpes
    t = tips_var.get()  # Nolasa izvēlēto tipu (Filma/Spēle) no izvēlnes
    z = ievade_zanrs.get().strip()  # Nolasa žanru un noņem liekās atstarpes
    s = statuss_var.get()  # Nolasa izvēlēto statusu (Plānots/Pabeigts) no izvēlnes

    if not n or not z:  # Pārbauda, vai nosaukums vai žanrs nav atstāts tukšs
        messagebox.showwarning("Brīdinājums", "Lūdzu, aizpildi gan nosaukumu, gan žanru!")  # Parāda brīdinājumu
        return  # Pārtrauc funkcijas izpildi

    try:  # Sāk pārbaudi, vai vērtējums ir derīgs skaitlis
        v = int(ievade_vertejums.get())  # Pārvērš ievadīto tekstu par veselu skaitli
        if v < 0 or v > 10:  # Pārbauda, vai skaitlis ir robežās no 0 līdz 10
            messagebox.showerror("Kļūda", "Vērtējumam jābūt skaitlim no 0 līdz 10!")  # Parāda kļūdu, ja ārpus robežām
            return  # Pārtrauc funkcijas izpildi
    except ValueError:  # Ja ievadīti burti vai lauks ir tukšs
        messagebox.showerror("Kļūda", "Vērtējumā jāievada vesels skaitlis!")  # Parāda kļūdu
        return  # Pārtrauc funkcijas izpildi

    katalogs.append({  # Pievieno jaunu vārdnīcu (ierakstu) kataloga sarakstam
        "nosaukums": n,  # Saglabā nosaukumu
        "tips": t,  # Saglabā tipu
        "zanrs": z,  # Saglabā žanru
        "vertejums": v,  # Saglabā vērtējumu
        "statuss": s  # Saglabā statusu
    })

    saglabat_datus()  # Saglabā atjaunoto sarakstu JSON failā

    ievade_nosaukums.delete(0, tk.END)  # Notīra nosaukuma ievades lauku
    tips_var.set("Filma")  # Atgriež tipa izvēlni uz noklusējumu "Filma"
    ievade_zanrs.delete(0, tk.END)  # Notīra žanra ievades lauku
    ievade_vertejums.delete(0, tk.END)  # Notīra vērtējuma ievades lauku
    statuss_var.set("Plānots")  # Atgriež statusa izvēlni uz noklusējumu "Plānots"
    atjaunot_sarakstu()  # Atjauno redzamo sarakstu logā

def dzest_ierakstu():  # Definē funkciju izvēlētā ieraksta dzēšanai
    izveletais = saraksta_logs.curselection()  # Iegūst sarakstā ieklikšķinātās rindas indeksu
    if not izveletais:  # Pārbauda, vai lietotājs ir kaut ko izvēlējies
        messagebox.showwarning("Brīdinājums", "Vispirms uzspied uz filmas vai spēles sarakstā!")  # Brīdina, ja nekas nav izvēlēts
        return  # Pārtrauc funkcijas izpildi

    ieraksts = redzamie_ieraksti[izveletais[0]]  # Atrod īsto ierakstu no redzamo ierakstu saraksta
    nosaukums = ieraksts["nosaukums"]  # Atrod izvēlētā ieraksta nosaukumu paziņojumam

    if messagebox.askyesno("Apstiprināt dzēšanu", f"Vai tiešām vēlies dzēst '{nosaukums}'?"):  # Prasa lietotājam apstiprinājumu
        katalogs.remove(ieraksts)  # Izdzēš konkrēto ierakstu no galvenā kataloga saraksta
        saglabat_datus()  # Saglabā izmaiņas JSON failā
        atjaunot_sarakstu()  # Atjauno redzamo sarakstu logā

def rediget_ierakstu(event=None):  # Definē funkciju esoša ieraksta statusa un vērtējuma rediģēšanai
    izveletais = saraksta_logs.curselection()  # Iegūst sarakstā izvēlētās rindas indeksu
    if not izveletais:  # Pārbauda, vai kaut kas ir ieklikšķināts
        messagebox.showwarning("Brīdinājums", "Vispirms izvēlies ierakstu, kuru vēlies rediģēt!")  # Parāda brīdinājumu
        return  # Pārtrauc funkcijas izpildi

    ieraksts = redzamie_ieraksti[izveletais[0]]  # Paņem īsto ieraksta vārdnīcu no redzamo ierakstu saraksta

    red_logs = tk.Toplevel(logs)  # Izveido nelielu uznirstošo logu rediģēšanai
    red_logs.title("Rediģēt ierakstu")  # Uzstāda uznirstošā loga virsrakstu
    red_logs.geometry("320x230")  # Uzstāda loga izmēru
    red_logs.configure(bg="#ffffff")  # Uzstāda baltu fona krāsu
    red_logs.resizable(False, False)  # Aizliedz mainīt izmēru
    red_logs.grab_set()  # Bloķē klikšķus galvenajā logā, kamēr rediģēšanas logs ir atvērts

    tk.Label(red_logs, text=ieraksts["nosaukums"], font=("Segoe UI", 12, "bold"), bg="#ffffff", fg="#1e293b").pack(pady=(15, 10))  # Parāda rediģējamā ieraksta nosaukumu

    tk.Label(red_logs, text="Jaunais statuss:", font=("Segoe UI", 10), bg="#ffffff", fg="#334155").pack()  # Uzraksts statusam
    jauns_statuss_var = tk.StringVar(value=ieraksts["statuss"])  # Mainīgais ar pašreizējo ieraksta statusu
    izvelne = tk.OptionMenu(red_logs, jauns_statuss_var, "Plānots", "Pabeigts")  # Nolaižamā izvēlne statusam
    izvelne.config(width=18, font=("Segoe UI", 10), bg="#f8fafc", relief=tk.SOLID, bd=1, highlightthickness=0)  # Noformē izvēlni
    izvelne.pack(pady=5)  # Novieto izvēlni logā

    tk.Label(red_logs, text="Jaunais vērtējums (0-10):", font=("Segoe UI", 10), bg="#ffffff", fg="#334155").pack()  # Uzraksts vērtējumam
    jauns_vert_ievade = tk.Entry(red_logs, width=22, font=("Segoe UI", 10), bg="#f8fafc", relief=tk.SOLID, bd=1, justify="center")  # Ievades lauks vērtējumam
    jauns_vert_ievade.insert(0, str(ieraksts["vertejums"]))  # Ieraksta laukā pašreizējo vērtējumu
    jauns_vert_ievade.pack(pady=5)  # Novieto ievades lauku logā

    def saglabat_izmainas():  # Iekšējā funkcija izmaiņu saglabāšanai
        try:  # Pārbauda, vai jaunais vērtējums ir derīgs skaitlis
            jauns_v = int(jauns_vert_ievade.get())  # Pārvērš tekstu par veselu skaitli
            if jauns_v < 0 or jauns_v > 10:  # Pārbauda robežas no 0 līdz 10
                messagebox.showerror("Kļūda", "Vērtējumam jābūt no 0 līdz 10!", parent=red_logs)  # Parāda kļūdu virs rediģēšanas loga
                return  # Pārtrauc saglabāšanu
        except ValueError:  # Ja ievadīti burti vai tukšums
            messagebox.showerror("Kļūda", "Vērtējumā jāievada vesels skaitlis!", parent=red_logs)  # Parāda kļūdu
            return  # Pārtrauc saglabāšanu

        ieraksts["statuss"] = jauns_statuss_var.get()  # Atjauno statusu tieši šajā ierakstā
        ieraksts["vertejums"] = jauns_v  # Atjauno vērtējumu tieši šajā ierakstā
        saglabat_datus()  # Saglabā izmaiņas JSON failā
        atjaunot_sarakstu()  # Atjauno redzamo sarakstu galvenajā logā
        red_logs.destroy()  # Aizver rediģēšanas logu

    tk.Button(red_logs, text="💾 Saglabāt izmaiņas", command=saglabat_izmainas, font=("Segoe UI", 10, "bold"), bg="#3b82f6", fg="white", activebackground="#2563eb", relief=tk.FLAT, padx=15, pady=5, cursor="hand2").pack(pady=12)  # Saglabāšanas poga

# --- LOGA UN VIZUĀLĀ NOFORMĒJUMA IZVEIDE ---

logs = tk.Tk()  # Izveido galveno programmas logu
logs.title("Filmu un spēļu katalogs v1.2")  # Uzstāda loga virsrakstu
logs.geometry("540x710")  # Uzstāda loga izmēru, lai ietilptu arī meklēšanas un filtra rīki
logs.configure(bg="#f0f4f8")  # Uzstāda gaiši zilganpelēku fona krāsu logam
logs.resizable(False, False)  # Aizliedz mainīt loga izmēru, lai nesabojātu izkārtojumu

virsraksts = tk.Label(logs, text="🎬 Mans filmu un spēļu katalogs", font=("Segoe UI", 16, "bold"), bg="#f0f4f8", fg="#1e293b")  # Izveido galveno virsrakstu
virsraksts.pack(pady=(15, 8))  # Novieto virsrakstu logā

# Meklēšanas josla
meklesanas_ramis = tk.Frame(logs, bg="#f0f4f8")  # Izveido rāmi meklēšanas laukam
meklesanas_ramis.pack(pady=(0, 8), padx=20, fill="x")  # Novieto meklēšanas rāmi logā

tk.Label(meklesanas_ramis, text="🔍 Meklēt:", font=("Segoe UI", 10, "bold"), bg="#f0f4f8", fg="#334155").pack(side=tk.LEFT, padx=(0, 8))  # Uzraksts "Meklēt:"
ievade_meklesana = tk.Entry(meklesanas_ramis, font=("Segoe UI", 10), bg="#ffffff", relief=tk.SOLID, bd=1)  # Izveido meklēšanas ievades lauku
ievade_meklesana.pack(side=tk.LEFT, fill="x", expand=True, ipady=3)  # Izstiepj meklēšanas lauku pa visu platumu
ievade_meklesana.bind("<KeyRelease>", atjaunot_sarakstu)  # Katru reizi, kad atlaiž taustiņu, saraksts automātiski atjaunojas

# Filtra pogas virs saraksta
filtru_ramis = tk.Frame(logs, bg="#f0f4f8")  # Izveido rāmi filtra pogām
filtru_ramis.pack(pady=(0, 8))  # Novieto filtru rāmi virs saraksta

filtra_pogas = {}  # Vārdnīca, kurā glabāsies visas 4 pogas ērtai krāsu maiņai
for nosaukums in ["Visi", "Tikai filmas", "Tikai spēles", "Plānotie"]:  # Cikls izveido visas 4 pogas
    poga = tk.Button(filtru_ramis, text=nosaukums, command=lambda n=nosaukums: mainit_filtru(n), font=("Segoe UI", 9, "bold"), bg="#e2e8f0", fg="#1e293b", relief=tk.FLAT, padx=12, pady=4, cursor="hand2")  # Izveido filtra pogu
    poga.pack(side=tk.LEFT, padx=4)  # Novieto pogas vienu otrai blakus
    filtra_pogas[nosaukums] = poga  # Saglabā pogu vārdnīcā

filtra_pogas["Visi"].config(bg="#3b82f6", fg="white")  # Sākumā iekrāso pogu "Visi" kā aktīvu

# Saraksta logs un ritjosla
saraksta_ramis = tk.Frame(logs, bg="#f0f4f8")  # Izveido rāmi sarakstam un tā ritjoslai
saraksta_ramis.pack(pady=5, padx=20)  # Novieto rāmi logā

ritjosla = tk.Scrollbar(saraksta_ramis)  # Izveido vertikālo ritjoslu (scrollbar)
ritjosla.pack(side=tk.RIGHT, fill=tk.Y)  # Novieto ritjoslu rāmja labajā pusē

saraksta_logs = tk.Listbox(saraksta_ramis, width=62, height=10, font=("Segoe UI", 10), bg="#ffffff", fg="#0f172a", selectbackground="#3b82f6", yscrollcommand=ritjosla.set)  # Izveido saraksta logu un piesaista ritjoslu
saraksta_logs.pack(side=tk.LEFT)  # Novieto saraksta logu rāmja kreisajā pusē
saraksta_logs.bind("<Double-Button-1>", rediget_ierakstu)  # Piesaista peles dubultklikšķi rediģēšanas funkcijai
ritjosla.config(command=saraksta_logs.yview)  # Savieno ritjoslas kustību ar saraksta ritināšanu

# Rediģēšanas un dzēšanas pogas
pogu_ramis = tk.Frame(logs, bg="#f0f4f8")  # Izveido rāmi, lai rediģēšanas un dzēšanas pogas stāvētu blakus
pogu_ramis.pack(pady=(5, 15))  # Novieto pogu rāmi zem saraksta

poga_rediget = tk.Button(pogu_ramis, text="✏️ Rediģēt izvēlēto", command=rediget_ierakstu, font=("Segoe UI", 10, "bold"), bg="#3b82f6", fg="white", activebackground="#2563eb", relief=tk.FLAT, padx=12, pady=4, cursor="hand2")  # Izveido zilu rediģēšanas pogu
poga_rediget.pack(side=tk.LEFT, padx=5)  # Novieto rediģēšanas pogu kreisajā pusē

poga_dzest = tk.Button(pogu_ramis, text="🗑️ Dzēst izvēlēto", command=dzest_ierakstu, font=("Segoe UI", 10, "bold"), bg="#ef4444", fg="white", activebackground="#dc2626", relief=tk.FLAT, padx=12, pady=4, cursor="hand2")  # Izveido sarkanu dzēšanas pogu
poga_dzest.pack(side=tk.LEFT, padx=5)  # Novieto dzēšanas pogu labajā pusē

# Jauna ieraksta pievienošanas forma
ievades_ramis = tk.LabelFrame(logs, text=" Pievienot jaunu ierakstu ", font=("Segoe UI", 11, "bold"), bg="#ffffff", fg="#334155", padx=20, pady=15)  # Izveido baltu rāmi ar virsrakstu ievades laukiem
ievades_ramis.pack(padx=20, fill="x")  # Novieto ievades rāmi logā un izstiepj pa visu platumu

tk.Label(ievades_ramis, text="Nosaukums:", font=("Segoe UI", 10), bg="#ffffff", fg="#334155").grid(row=0, column=0, sticky="w", pady=5)  # Izveido uzrakstu "Nosaukums:" 0. rindā
ievade_nosaukums = tk.Entry(ievades_ramis, width=32, font=("Segoe UI", 10), bg="#f8fafc", relief=tk.SOLID, bd=1)  # Izveido ievades lauku nosaukumam
ievade_nosaukums.grid(row=0, column=1, pady=5, padx=(10, 0))  # Novieto nosaukuma lauku blakus uzrakstam

tk.Label(ievades_ramis, text="Tips:", font=("Segoe UI", 10), bg="#ffffff", fg="#334155").grid(row=1, column=0, sticky="w", pady=5)  # Izveido uzrakstu "Tips:" 1. rindā
tips_var = tk.StringVar(value="Filma")  # Izveido mainīgo tipa izvēlnei ar sākuma vērtību "Filma"
izvelne_tips = tk.OptionMenu(ievades_ramis, tips_var, "Filma", "Spēle")  # Izveido nolaižamo izvēlni (OptionMenu) tipam
izvelne_tips.config(width=27, font=("Segoe UI", 10), bg="#f8fafc", relief=tk.SOLID, bd=1, highlightthickness=0)  # Noformē tipa izvēlnes izskatu
izvelne_tips.grid(row=1, column=1, pady=5, padx=(10, 0), sticky="w")  # Novieto tipa izvēlni 1. rindā

tk.Label(ievades_ramis, text="Žanrs:", font=("Segoe UI", 10), bg="#ffffff", fg="#334155").grid(row=2, column=0, sticky="w", pady=5)  # Izveido uzrakstu "Žanrs:" 2. rindā
ievade_zanrs = tk.Entry(ievades_ramis, width=32, font=("Segoe UI", 10), bg="#f8fafc", relief=tk.SOLID, bd=1)  # Izveido ievades lauku žanram
ievade_zanrs.grid(row=2, column=1, pady=5, padx=(10, 0))  # Novieto žanra lauku 2. rindā

tk.Label(ievades_ramis, text="Vērtējums (0-10):", font=("Segoe UI", 10), bg="#ffffff", fg="#334155").grid(row=3, column=0, sticky="w", pady=5)  # Izveido uzrakstu "Vērtējums:" 3. rindā
ievade_vertejums = tk.Entry(ievades_ramis, width=32, font=("Segoe UI", 10), bg="#f8fafc", relief=tk.SOLID, bd=1)  # Izveido ievades lauku vērtējumam
ievade_vertejums.grid(row=3, column=1, pady=5, padx=(10, 0))  # Novieto vērtējuma lauku 3. rindā

tk.Label(ievades_ramis, text="Statuss:", font=("Segoe UI", 10), bg="#ffffff", fg="#334155").grid(row=4, column=0, sticky="w", pady=5)  # Izveido uzrakstu "Statuss:" 4. rindā
statuss_var = tk.StringVar(value="Plānots")  # Izveido mainīgo statusa izvēlnei ar sākuma vērtību "Plānots"
izvelne_statuss = tk.OptionMenu(ievades_ramis, statuss_var, "Plānots", "Pabeigts")  # Izveido nolaižamo izvēlni (OptionMenu) statusam
izvelne_statuss.config(width=27, font=("Segoe UI", 10), bg="#f8fafc", relief=tk.SOLID, bd=1, highlightthickness=0)  # Noformē statusa izvēlnes izskatu
izvelne_statuss.grid(row=4, column=1, pady=5, padx=(10, 0), sticky="w")  # Novieto statusa izvēlni 4. rindā

poga_pievienot = tk.Button(logs, text="➕ Pievienot katalogam", command=pievienot_ierakstu, font=("Segoe UI", 11, "bold"), bg="#10b981", fg="white", activebackground="#059669", relief=tk.FLAT, padx=20, pady=8, cursor="hand2")  # Izveido zaļu pievienošanas pogu
poga_pievienot.pack(pady=15)  # Novieto pievienošanas pogu loga apakšā

atjaunot_sarakstu()  # Pirmo reizi aizpilda saraksta logu ar ielādētajiem datiem
logs.mainloop()  # Palaiž Tkinter galveno ciklu, kas uztur logu atvērtu