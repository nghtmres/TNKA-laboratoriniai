# 2 laboratorinis darbas — Rekomendacija platformai

Vardas, pavardė: Nojus Kėvelaitis
Data: 2026-10-01
Python / pandas / scikit-learn versijos: Python 3.13.14 / pandas 3.0.3 / scikit-learn 1.9.1

Duomenų rinkinys: books_gutenberg_4000.csv
Kūrinių po valymo: 4000
Pašalinta tuščių / pasikartojančių: 0 / 0
Tekstinis laukas: subjects ir bookshelves. subjects nurodo konkrečias knygos temas, o bookshelves – bendresnes kategorijas.
TF-IDF nustatymai: standartinis TfidfVectorizer tokenizavimas, angliški stop-žodžiai, min_df=2, max_features=5000, unigramai.
Sėkla ir užklausų parinkimo metodas: naudojant RANDOM_SEED=42 atsitiktinai atrinkta 15 knygų, o iš jų su sėkla 43 pasirinktos 5 užklausos.
Tuščių tekstinių laukų po paruošimo: 0.

## 1. Pradinė analizė (be DI)

| Užklausos kūrinys | Kokių rekomendacijų tikiuosi ir kodėl | Sunki? |
| --- | --- | --- |
| The Essays of Arthur Schopenhauer; Counsels and Maxims | Tikiuosi jo filosofijos, etikos ir gyvenimo principų, nes  | Taip |
| The Silent Barrier | Tikiuosi nuotykių, kelionių ir paslapčių istorijų, nes knygos temose matosi "Adventure stories"/"Mystery fiction" | Ne |
| Confessions of St. Augustine | Tikiuosi religinio veikėjo biografijos, nes temos susijusios su krikščionybe ir katalikais | Ne |
| The Press-Gang Afloat and Ashore | Tikiuosi Didžiosios Britanijos laivyno ir karo istorijos, nes nurodyta kategorija - karo istorija | Taip |
| The Bābur-nāma in English | Tikiuosi Mogolų imperijos istorijos ir memuarų, nes temos yra Babūras ir Mogolų imperija | Ne |

## 2. Kontroliuojamas pakeitimas: prognozė prieš bandymą

Kas keičiama: Knygų temos (subjects) tekstiniame lauke pakartojamos du kartus, todėl jos gauna daugiau svorio nei bendros bookshelves kategorijos.
Kas turėtų pagerėti: Turėtų sumažėti vien pagal bendras istorijos, biografijos ar literatūros kategorijas parenkamų nesusijusių knygų. Ypač turėtų pagerėti Bābur-nāma ir Confessions of St. Augustine rekomendacijos.
Kas gali pablogėti: Knygoms, kurių subjects laukas trumpas arba per daug specifinis, rekomendacijos gali tapti siauresnės, o naudingos bendros kategorijos turės mažiau įtakos.

## 3. Trys paleidimai tose pačiose užklausose

| Užklausa | A · populiarumo bazinis | B · pradinis TF-IDF | C · pakeistas TF-IDF | Sutapimai su 1 dalimi |
| --- | --- | --- | --- | --- |
| Q1 – Schopenhauer | Pride and Prejudice; Moby Dick; The Secret of Chimneys; The Odyssey; The Adventures of Sherlock Holmes | The Wisdom of Life; Book of Wise Sayings; The Simple Life; As a Man Thinketh; Franklin’s Way to Wealth |The Wisdom of Life; The Simple Life; Book of Wise Sayings; Principles of Morals; Seneca’s Morals | B iš dalies sutapo, o C pateikė daugiau tiesiogiai su etika ir gyvenimo principais susijusių knygų. |
| Q2 – The Silent Barrier | Pride and Prejudice; Moby Dick; The Secret of Chimneys; The Odyssey; The Adventures of Sherlock Holmes | My Friend the Chauffeur; Set in Silver; Baron Munchausen; The Tomb of Ts’in; Catriona | Baron Munchausen; My Friend the Chauffeur; Set in Silver; Heidi; Heidi (Gift Edition) | B ir C iš dalies atitiko nuotykių bei kelionių lūkestį, tačiau C per stipriai sureagavo į Šveicarijos temą. |
| Q3 – St. Augustine | Pride and Prejudice; Moby Dick; The Secret of Chimneys; The Odyssey; The Adventures of Sherlock Holmes | The Confessions of St. Augustine; Mycenæ; Discoveries Among the Ruins of Nineveh and Babylon; Great Zimbabwe; Troy and Its Remains | The Confessions of St. Augustine; Mycenæ; Great Zimbabwe; Discoveries Among the Ruins of Nineveh and Babylon; The Last Days of Pompeii | Sutapo tik pirmoji rekomendacija. Kitos knygos daugiausia buvo apie archeologiją ir išnykusius miestus. |
| Q4 – The Press-Gang | Pride and Prejudice; Moby Dick; The Secret of Chimneys; The Odyssey; The Adventures of Sherlock Holmes | A History of Sea Power; A History of the British Army; Critical, Historical, and Miscellaneous Essays; Memoirs of Admiral Lord Beresford; The Influence of Sea Power Upon History | Naval Songs and Ballads; Memoirs of Admiral Lord Beresford; The Autobiography of Phineas Pett; A History of the British Army; The Evolution of Naval Armament | B daugiausia sutapo, o C pateikė dar daugiau tiesiogiai su Didžiosios Britanijos laivynu susijusių knygų. |
| Q5 – Bābur-nāma | Pride and Prejudice; Moby Dick; The Secret of Chimneys; The Odyssey; The Adventures of Sherlock Holmes | Memoirs of Jahangir Vol. 2; Memoirs of Jahangir Vol. 1; The Old Pike; The Influence of Sea Power Upon History; The Life of a Conspirator | Memoirs of Jahangir Vol. 2; Memoirs of Jahangir Vol. 1; Decline and Fall of the Roman Empire Vol. 2; Vol. 5; Vol. 6 | Abiejuose TF-IDF modeliuose lūkestį atitiko pirmos dvi rekomendacijos. |

Ar prognozė pasitvirtino? Kokia nauda ir kokia kaina (bent du konkretūs kūriniai):

Prognozė pasitvirtino tik iš dalies. C modelis pagerino Schopenhauerio užklausą, nes atsirado Hume ir Senekos etikos kūriniai. Taip pat pagerėjo „The Press-Gang Afloat and Ashore“ rezultatai – buvo pateikta daugiau konkrečiai su laivynu susijusių knygų. Tačiau „Confessions of St. Augustine“ rezultatai nepagerėjo, o „The Bābur-nāma in English“ atveju atsirado per daug bendrų Romos imperijos istorijos knygų. Todėl didesnis subjects svoris padėjo ne visoms užklausoms.


## 4. Trys nesėkmingos rekomendacijos

| Užklausa ir sistemos atsakymas | Kodėl skaitytojui ar žiūrovui netinka | Tikėtina priežastis | Sprendimas arba kodėl neišvengiama |
| --- | --- | --- | --- |
| 1 Confessions of St. Augustine → The Confessions of St. Augustine | Tai iš esmės tas pats kūrinys kitu pavadinimu, todėl skaitytojas negauna naujos rekomendacijos. | Pašalinti tik visiškai vienodi pavadinimai, bet ne alternatyvūs to paties kūrinio leidimai. | Normalizuoti pavadinimus, šalinti pradžioje esantį „The“ ir tikrinti autoriaus bei temų sutapimą. |
| 2 Confessions of St. Augustine → Mycenæ | Archeologinė knyga neatitinka religinės biografijos lūkesčio. | Abi knygos turi frazę „Extinct city“, todėl retas sutampantis terminas gavo didelį TF-IDF svorį. | Pašalinti arba sumažinti pernelyg bendrų geografinių apibūdinimų, tokių kaip „Extinct city“, svorį. |
| 3 The Bābur-nāma in English → History of the Decline and Fall of the Roman Empire | Romos imperijos istorija nėra tiesiogiai susijusi su Babūru ar Mogolų imperija. | Modelis rėmėsi bendrais žodžiais „history“ ir „empire“, nes išsamesnių aprašymų rinkinyje nėra. | Didesnį svorį suteikti konkretiems vardams ir imperijų pavadinimams arba naudoti išsamesnius knygų aprašymus. |

Atvejis, kur bazinis modelis atrodė geriau (arba kodėl neradote):

Neradau atvejo, kuriame populiarumo bazinis modelis būtų turiniu geresnis už TF-IDF. Jis visoms užklausoms pateikė tas pačias penkias populiariausias knygas ir neatsižvelgė į pasirinktos knygos temą.

## 5. Rekomendacija platformai

Platformai rekomenduočiau naudoti C variantą, kuriame subjects laukui suteikiamas didesnis svoris. Jis pateikė tikslesnes Schopenhauerio bei Didžiosios Britanijos laivyno rekomendacijas. Kompromisas yra tai, kad reti arba bendri temų žodžiai kartais tampa per daug svarbūs ir pateikia nesusijusias knygas.

Žmogaus redaktoriaus dar reikėtų tikrinant alternatyvius to paties kūrinio leidimus, labai trumpus metaduomenis ir rekomendacijas, kurios remiasi tik viena bendra vieta ar istorine sąvoka.

## 6. Šaltiniai ir DI deklaracija

Šaltiniai:

books_gutenberg_4000.csv, pateiktas laboratorinio darbo medžiagoje.
pandas dokumentacija.
scikit-learn dokumentacija: TfidfVectorizer ir cosine_similarity.

DI deklaracija: ChatGPT naudojau Python kodo rengimui ir ataskaitos teksto redagavimui. Visus rezultatus patikrinau pats paleisdamas programą ir palygindamas rekomendacijas su CSV faile pateiktomis temomis. Patikrintas pasiūlymas buvo du kartus pakartoti subjects lauką. Šį pasiūlymą priėmiau tik iš dalies: jis pagerino Schopenhauerio ir „The Press-Gang Afloat and Ashore“ rezultatus, bet neišsprendė „Confessions of St. Augustine“ bei „The Bābur-nāma in English“ problemų.