# L3 · „Ozo šalies burtininko“ santraukos

**Studentų užduotis · 2026-10-23 redakcija**

## Ką darome ir kodėl

Palyginame, kaip trys metodai sutrumpina tą pačią „Ozo šalies burtininko“ ištrauką. Svarbu išlaikyti veikėjus, veiksmus, jų priežastis ir kelionės tikslus. Sklandus tekstas gali būti netikslus, o pažodžiui atrinkti sakiniai gali praleisti pagrindinį įvykį.

## Duomenys

Abiem grupėms pateikiamos 12 angliško L. Franko Baumo originalo ištraukų, po vieną iš I–XII skyrių. OZ-01–08 – validavimas ir bandymai; OZ-09–12 – galutinis palyginimas. Modelio šiame darbe nemokome. Visa knyga neskaitoma ir nesantraukinama vienu paleidimu. Ankstesnių 1200 straipsnių / 200 testo tekstų reikalavimas šioje užduotyje pakeistas 12 ištraukų analize. Tai mažas mokomasis bandymas, ne bendras modelių reitingas.

## 1. Pirmiausia perskaitykite patys

Išspręstas OZ-03 pavyzdys parodo darbo eigą. Savarankiškai, be DI ir prieš žiūrėdami referencijas, išanalizuokite 5 kitas validavimo ištraukas: OZ-01, OZ-02, OZ-04 ir dvi dėstytojo paskirtas iš OZ-05–08. Kiekvienai užrašykite bent 3 svarbius įvykius / faktus ir savo 2–3 sakinių santrauką. Prie kiekvieno fakto nurodykite jį pagrindžiantį šaltinio sakinį. Dėstytojas užfiksuoja pradinį variantą.

## 2. Palyginkite tris metodus

A: Lead-2 automatiškai paima pirmus du sakinius. B: student_methods.py įgyvendinkite embeddingų atranką: pateiktas užfiksuotas MiniLM encoderis kiekvieną sakinį paverčia 384 skaičių vektoriumi. Apskaičiuokite sakinių vektorių vidurkį (ištraukos centrą), normalizuokite jį, apskaičiuokite kiekvieno sakinio kosinusinį panašumą į centrą ir išrinkite 2 didžiausio balo sakinius. Grąžinkite juos pradine tvarka. Tai esamų sakinių atranka, ne naujo teksto generavimas. Vienai savo ištraukai pateikite balų ir atrinktų sakinių lentelę. C: pateiktu evaluate.py paleiskite užfiksuotą T5-small. Jam pateikiama tik ištrauka su summarize: prefiksu, be referencinės santraukos ar knygos siužeto iš interneto. Generavimas nėra tiesiog sakinių kopijavimas.

## 3. Vienas kontroliuojamas eksperimentas

Prieš paleidimą užrašykite hipotezę: ar padidinus max_new_tokens nuo 32 iki 64 santrauka dažniau išlaikys kelionės tikslą / priežastį? Visoms 8 validavimo ištraukoms palyginkite abi ribas; modelis, įvestys, batch_size=4, num_beams=2 ir do_sample=False nekinta. Matuokite ROUGE, tikrą žodžių skaičių, laiką ir nutrūkusius sakinius. Didesnė riba negarantuoja geresnės santraukos. Pradinės hipotezės po bandymo neperrašykite.

## 3b. Savarankiškas metodo pataisymas

Pasirinkite vieną konkretų pastebėtą metodo trūkumą ir pagrįskite jį validavimo ištraukos pavyzdžiu. Pasiūlykite ir kode įgyvendinkite vieną nedidelį pataisymą, pavyzdžiui, atrenkant antrą sakinį mažinti beveik vienodų sakinių pasikartojimą. Prieš bandymą užrašykite, ką ir kodėl tikitės pagerinti. Su visomis tomis pačiomis 8 validavimo ištraukomis palyginkite pradinį ir pataisytą metodą; kitus nustatymus palikite vienodus. Pateikite lentelę prieš / po: ROUGE-1/2/L F1, išvesties ilgis ir bent 3 ištraukų šaltiniu pagrįsta pasirinkto trūkumo patikra. Parodykite konkrečias abiejų variantų išvestis ir paaiškinkite, kur pataisymas padėjo, nepakeitė rezultato ar pakenkė. Pagerėjimas neprivalomas: vertinamas pagrįstas bandymas ir išvada. Vien ilgio 32 / 64 palyginimo ar neutralaus įvado bandymo šiam punktui neužtenka; reikia atskiro metodo pakeitimo. Išsaugokite bazinį metodą ir jo rezultatus. Pataisymo neparinkite ir nederinkite pagal testo OZ-09–12 rezultatus; privalomas galutinis trijų bazinių metodų palyginimas lieka nepakeistas. Modelių svorių mokyti nereikia. Šis punktas vertinamas esamo eksperimento kriterijaus ribose; bendri svoriai nesikeičia.

## 4. Galutinis palyginimas ir klaidos

Pasirinkę ilgio ribą validavime, vieną kartą palyginkite visus 3 metodus su visomis 4 testo ištraukomis. Pateikite dokumentų ROUGE-1/2/L F1 vidurkius. Darbinės referencijos parengtos konkrečiai ištraukai, bet nėra vienintelė teisinga santrauka; faktus spręskite pagal šaltinį. Trims savarankiškai analizuotoms ištraukoms sudarykite bent 3 faktų lentelę: išlaikytas / dalinis / praleistas / pakeistas. Atskirai užfiksuokite nepagrįstus teiginius. Vieną validavimo ištrauką papildykite neutraliu įvadu ir patikrinkite atsparumą, svorių nekeisdami.

## 5. Ką pateikti ir parodyti gynime

Pateikite kodą ir konfigūraciją, 5 pradines analizes, hipotezę prieš bandymą, abiejų ilgio sąlygų išvestis, visų 4 testo tekstų rezultatus, 3 faktų lenteles ir 1–2 psl. išvadą. 6–8 min. gynime gausite naują trumpą knygos ištrauką: išskirkite faktus, prieš paleidimą prognozuokite, paleiskite metodus ir paaiškinkite vieno ilgio ar įvado pakeitimo rezultatą. DI leidžiamas programavimo pagalbai po pradinio taško; ne savarankiškame taške ar gynime. Nereikalaujama, kad T5 laimėtų.

## Ryšys su paskaitomis ir vertinimo kriterijai

5–6: kosinusinis panašumas ir embeddingai; 7: jau apmokyto modelio tokenų prognozės supratimas (be svorių mokymo šiame darbe); 8: sąžiningas vertinimas; 9: transformeris, santraukų metodai ir ROUGE; 10: generavimo parametrai; 11: faktinės klaidos ir išvados. Kriterijų svoriai /100: pradinė analizė 15, metodai 20, kontroliuojamas eksperimentas 25, faktų analizė 15, gynimas 25. Šie svoriai taikomi L3 įvertinimo viduje, perskaičiuojant į Moodle nustatytą pažymio skalę. Pateikimo terminas nurodytas Moodle.

## Terminai

Lead-2 – pirmi du sakiniai. T5 (Text-to-Text Transfer Transformer) – parengtas tekstą generuojantis transformeris. ROUGE (Recall-Oriented Understudy for Gisting Evaluation) – žodžių / jų sekų sutapimo su referencija metrikos. Jos nematuoja faktų teisingumo.

[Išspręstas pavyzdys](worked_lt.html) · [Paleidimas](RUN.md) · [Šaltinis ir duomenys](DATA.md)


## Kas yra T5?

T5 (Text-to-Text Transfer Transformer) – iš anksto apmokytas modelis „tekstas į tekstą“. Encoderis apdoroja ištrauką, decoderis pagal ją po vieną prognozuoja santraukos tokenus. T5 gali performuluoti ir suklysti; čia naudojame T5-small su maždaug 60 milijonų parametrų, ne mokome jį nuo nulio. MiniLM pateikia vektorius, T5 pateikia naują tekstą. Nei vieno modelio svorių šiame darbe neatnaujiname.

[Modelio aprašas](https://huggingface.co/google-t5/t5-small) · [MiniLM encoderis](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2).
