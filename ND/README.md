# E-commerce FAQ Pokalbių Robotas (TF-IDF + Cosine Similarity)

Paieška pagrįstas (retrieval-based) DUK pokalbių robotas el. parduotuvei, sukurtas naudojant Python ir `scikit-learn`.

## Duomenų šaltinis
Duomenų rinkinys (`faq_data.json`) sukurtas savarankiškai pavyzdinei (fiktyviai) elektroninei parduotuvei. Rinkinyje yra 10 intencijų (po 3 klausimo formuluotes kiekvienai), jame nėra jokių tikrų įmonių ar asmens duomenų.

## Veikimo principas
1. **Teksto paruošimas:** įvestis paverčiama mažosiomis raidėmis, pašalinami skyrybos ženklai ir dažni lietuviški klausiamieji / jungiamieji žodžiai (`ar`, `kaip`, `kokia`, `kiek` ir kt.), kad jie neiškreiptų panašumo skaičiavimo.
2. **Vektorizacija:** naudojamas `TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5))`, kuris skaido tekstą į 3–5 simbolių sekas žodžių ribose. Tai leidžia geriau atpažinti lietuviškas žodžių galūnes bei smulkias rašybos klaidas.
3. **Paieška:** apskaičiuojamas kosinuso panašumas (`cosine_similarity`) tarp vartotojo užklausos ir visų žinių bazės formuluočių.
4. **Slenkstis:** jei didžiausias panašumas siekia bent `0.32`, pateikiamas atitinkamas atsakymas; kitu atveju robotas praneša, kad informacijos neturi.

## Žinomi apribojimai
* **Sinonimai ir semantika:** TF-IDF remiasi paviršiniu simbolių ir žodžių sutapimu, todėl stipriai perfrazuoti klausimai, kuriuose naudojami visiškai kiti žodžiai (sinonimai), gali gauti žemą panašumo įvertį ir likti neatpažinti.
* **Sudėtingos rašybos klaidos:** nors simbolių n-gramos (`char_wb`) padeda su nedidelėmis klaidomis ar galūnėmis, kelios klaidos tame pačiame trumpame žodyje gali smarkiai sumažinti panašumo balą.

## Kaip paleisti
1. Įsidiekite reikiamą biblioteką:
   ```bash
   pip install -r requirements.txt
   ```
2. Paleiskite programą:
   ```bash
   python chatbot.py
   ```
3. Pasirinkite `1` interaktyviam pokalbiui arba `2` automatiniam 20 klausimų testui paleisti.
