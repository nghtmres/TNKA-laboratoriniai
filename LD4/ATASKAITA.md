# 4 laboratorinis darbas: Mažas GPT asistentas (`software` tema)

**Atliko:** Nojus Kėvelaitis (DIEf-24)  
**Pasirinkta tema:** `software` (Python standartinės bibliotekos žinynas, kalba: `LT`)  
**Duomenų apimtis:** 500 kortelių (350 mokymui, 100 validavimui, 50 testavimui; sugeneruota 2100 mokymo, 200 validavimo ir 100 testavimo klausimų)

---

## 1. Rankinis patikrinimas ir priežastinė kaukė (Causal Mask)

Prieš naudojant modelį ranka patikrinti pirmieji 2 validavimo įrašai (`importlib.metadata.EntryPoints.groups`). Pateikta kortelė:
> `Reference metadata. Title : importlib.metadata.EntryPoints.groups ; module : importlib.metadata ; kind : method ; required : 0 ; keyword_only : 0 ;`

* **1 klausimas:** *„Ar nurodytas kintamas argumentų skaičius?“* → Atsakymas: **`unknown`**, nes kortelėje nėra lauko `variadic`.
* **2 klausimas:** *„Ar nurodytas asinchroninis API?“* → Atsakymas: **`unknown`**, nes kortelėje nėra lauko `async`.

### 4 tokenų priežastinė kaukė (`1` = mato, `0` = paslėpta)

| Pozicija | Mato `T0` | Mato `T1` | Mato `T2` | Mato `T3` | Ką mato iš viso |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **`T0`** | **1** | 0 | 0 | 0 | Tik save (`T0`) |
| **`T1`** | **1** | **1** | 0 | 0 | `T0, T1` |
| **`T2`** | **1** | **1** | **1** | 0 | `T0, T1, T2` |
| **`T3`** | **1** | **1** | **1** | **1** | `T0, T1, T2, T3` |

**Kodėl ateities tokenai privalo būti paslėpti:** mokymo metu modeliui paduodama visa seka vienu metu: `[kontekstas + klausimas + teisingas_atsakymas]`. Be priežastinės kaukės (`-inf` viršutinėje trikampėje matricoje prieš `softmax`) modelis tiesiog matytų teisingą atsakymą sekančioje pozicijoje ir jį nusikopijuotų, užuot išmokęs atsakymą išvesti iš konteksto.

---

## 2. Modelio architektūra, mokymas ir paleidimas

* **Architektūra:** 2 Transformerio dekoderio blokai, `dim=64`, `heads=2`, `context=128`, `batch=32`, `lr=0.002`, `seed=42`, žodyno dydis – `424` tokenai, bendras parametrų skaičius – **`129 960`**.
* **Aplinka ir trukmė:** mokyta nuo atsitiktinių svorių ant CPU (`Python 3.11.9`, `PyTorch 2.15.0`). Mokymas sustojo ties **1000 žingsniu** per **11.85 s** (validavimo `EM = 0.995`, `validation_loss = 0.009`).
* **Išsaugoto modelio vieta:** `outputs/software_LT/best.pt` (kartu su `training.json` ir `history.json`).

### Atkūrimo ir paleidimo instrukcija
```bash
# 1. Virtualios aplinkos paruošimas
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt

# 2. Modelio mokymas nuo nulio
.venv\Scripts\python core.py --data data/software --out outputs/software_LT --lang LT --minutes 30

# 3. Žiniatinklio sąsajos (UI) paleidimas (http://127.0.0.1:8904)
.venv\Scripts\python app.py --topic software --checkpoint outputs/software_LT/best.pt
```

### Mokymo nuostolio kreivė ir veikianti sąsaja

![Mokymo ir validavimo nuostolio kreivė](loss_curve.png)

![Veikianti GPT asistento sąsaja](ui_screenshot.png)

---

## 3. Trijų sąlygų ir bazinių metodų palyginimas

Visi bandymai atlikti su tuo pačiu modeliu (`outputs/software_LT/best.pt`) validavimo (`n=200`) ir testavimo (`n=100`) rinkiniuose. Detalūs rodikliai taip pat išsaugoti faile `EXPERIMENT_RESULTS.csv`.

| Rinkinys | Sąlyga / metodas | Bendras EM | Atsakomų EM | Neatsakomų `unknown` | Paieškos `RetTop1` |
| :--- | :--- | :---: | :---: | :---: | :---: |
| Validation | `no_source` (be šaltinio) | 28.0 % (56/200) | 12.0 % (19/158) | 88.1 % (37/42) | Netaikoma |
| Validation | `correct_card` (teisinga kortelė) | **99.5 % (199/200)** | **99.4 % (157/158)** | **100.0 % (42/42)** | Netaikoma |
| Validation | `retrieved_card` (LSA paieška) | 76.5 % (153/200) | 83.5 % (132/158) | 50.0 % (21/42) | 30.0 % (60/200) |
| Validation | `training_majority` (dažniausias atsakymas) | 49.0 % (98/200) | 55.1 % (87/158) | 26.2 % (11/42) | Netaikoma |
| Validation | `field_reading_rule` (taisyklė iš kortelės) | 77.0 % (154/200) | 84.2 % (133/158) | 50.0 % (21/42) | 29.5 % (59/200) |
| **Test** | `no_source` (be šaltinio) | 37.0 % (37/100) | 18.7 % (14/75) | 92.0 % (23/25) | Netaikoma |
| **Test** | `correct_card` (galutinis testas) | **99.0 % (99/100)** | **98.7 % (74/75)** | **100.0 % (25/25)** | Netaikoma |
| **Test** | `retrieved_card` (galutinis testas) | **60.0 % (60/100)** | 69.3 % (52/75) | 32.0 % (8/25) | **20.0 % (20/100)** |
| **Test** | `training_majority` (dažniausias atsakymas) | 49.0 % (49/100) | 54.7 % (41/75) | 32.0 % (8/25) | Netaikoma |
| **Test** | `field_reading_rule` (taisyklė iš kortelės) | 60.0 % (60/100) | 69.3 % (52/75) | 32.0 % (8/25) | 20.0 % (20/100) |

**Kodėl taisyklė lenkia GPT?** Kortelės struktūra yra griežtai fiksuota (`raktas : reikšmė ;`), todėl paprasta taisyklė deterministiškai nuskaito reikšmę be klaidų (`77.0 %` vs. `76.5 %` validavime), kai paieška grąžina tą patį dokumentą. Visgi galutiniame teste (`60.0 %` vs. `60.0 %`) GPT parodė lygiai tokį patį tikslumą kaip ir taisyklė.

---

## 4. Pataisymo eksperimentas (prieš ir po)

* **Pirminė prognozė:** paieškai paduodant pilną klausimo tekstą kartu su funkcijos pavadinimu, klausimo žodžiai įneša triukšmo į TF-IDF/LSA vektorius. Tikėtasi, kad ieškant tik pagal pavadinimą (`title_only=True`), pagerės `RetTop1` ir bendras EM.
* **Palyginimas:**
  * **Prieš (`title_only=False`):** `RetTop1 = 59/200 (29.50 %)`, bendras `EM = 76.50 %`.
  * **Po (`title_only=True`):** `RetTop1 = 60/200 (30.00 %)`, bendras `EM = 76.50 %`.
* **Pagrindimas:** pagerėjimas minimalus (`+1` dokumentas), nes pagrindinė LSA klaida kyla ne dėl klausimo žodžių, o dėl to, kad LSA prastai skiria metodus, priklausančius tam pačiam moduliui ar klasei (pvz., grąžina `EntryPoints.names` vietoj `EntryPoints.groups`).

---

## 5. Trijų konkrečių klaidų analizė

1. **`imaplib.IMAP4.list`** (*„Ar nurodytas kintamas argumentų skaičius?“*): tikras kontekstas neturi lauko `variadic` (etalonas `unknown`), tačiau LSA paieška grąžino kito `imaplib` metodo kortelę su `variadic : no`, todėl GPT atsakė `no` (**paieškos klaida**).
2. **`tarfile.nts`** (*„Kiek nurodyta privalomų pozicinių parametrų?“*): tikroje kortelėje nurodyta `required : 3`, tačiau paieška parinko kitą funkciją su `required : 2`, todėl GPT grąžino `2` (**paieškos klaida**).
3. **`smtplib.SMTP.helo`** (*„Kiek nurodyta privalomų pozicinių parametrų?“*): tikroje kortelėje yra `required : 0`, tačiau paieška parinko metodą su `required : 1`, todėl GPT grąžino `1` (**paieškos klaida**).

---

## 6. 10 savų klausimų bandymai

| # | Tipas | Funkcija / šaltinis | Klausimas | Laukiamas | GPT atsakė | Vertinimas |
| :-: | :--- | :--- | :--- | :---: | :---: | :--- |
| 1 | Šablonas | `inspect.classify_class_attrs` | Kuris modulis nurodytas? | `unknown` | `inspect` | Paieškos klaida |
| 2 | Šablonas | `inspect.classify_class_attrs` | Kiek nurodyta privalomų pozicinių parametrų? | `unknown` | `1` | Paieškos klaida |
| 3 | Šablonas | `inspect.classify_class_attrs` | Ar nurodytas asinchroninis API? | `no` | `no` | Teisingai |
| 4 | Šablonas | `importlib.metadata.EntryPoints.groups` | Ar nurodytas kintamas argumentų skaičius? | `unknown` | `unknown` | Teisingai |
| 5 | Šablonas | `importlib.metadata.EntryPoints.groups` | Koks API tipas nurodytas? | `method` | `method` | Teisingai |
| 6 | Šablonas | `pathlib.Path.home` | Kuris modulis nurodytas? | `pathlib` | `pathlib` | Teisingai |
| 7 | Šablonas | `pathlib.Path.home` | Kiek nurodyta privalomų pozicinių parametrų? | `0` | `0` | Teisingai |
| 8 | Laisvas | `pathlib.Path.home` | Kokiam moduliui priklauso ši funkcija? | `pathlib` | `unknown` | Modelio klaida (nežinomas šablonas) |
| 9 | Laisvas | `pathlib.Path.home` | Kiek būtinų argumentų reikia šiai funkcijai? | `0` | `0` | Teisingai |
| 10 | Laisvas | `pathlib.Path.home` | Ar tai metodas, ar paprasta funkcija? | `unknown` | `no` | Modelio klaida (nežinomas šablonas) |

---

## 7. Galutinės išvados

Mažas decoder-only GPT modelis (`129 960` parametrų), apmokytas nuo nulio per `11.85 s`, labai tiksliai išmoksta struktūrizuotų kortelių skaitymą (`99.5 %` validavime ir `99.0 %` teste su teisinga kortele) bei visiškai nesukuria haliucinacijų, kai laukas pašalintas (`100 %` susilaikymas `unknown`). Pagrindinė visos sistemos silpnoji vieta yra LSA paieška (`RetTop1` tik `30.0 %` validavime ir `20.0 %` teste), kuri dažnai grąžina netinkamą metodą iš to paties modulio. Taip pat laisvai suformuluotų klausimų bandymai (`1/3` teisingų) parodė, kad mažas modelis stipriai prisiriša prie 6 mokymo metu matytų klausimų formuluočių.