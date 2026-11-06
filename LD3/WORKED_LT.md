# Išspręstas L3 pavyzdys · Dorotė ir Kaliausė

Kaliausė negali nulipti nuo kuolo. Dorotė ją nukelia. Dorotė keliauja pas Ozą, nes nori grįžti į Kanzasą; Kaliausė nori gauti smegenų. Dorotė leidžia prisijungti, bet nežada, kad Ozas tikrai padės.

## Mano santrauka

Dorotė išlaisvina Kaliausę ir leidžia keliauti kartu į Smaragdo miestą. Dorotė tikisi grįžti į Kanzasą, o Kaliausė tikisi iš Ozo gauti smegenų.

## Lead-2: pirmi du sakiniai

“I’m not feeling well,” said the Scarecrow, with a smile, “for it is very tedious being perched up here night and day to scare away crows.” “Can’t you get down?” asked Dorothy.

## Embeddingų atranka: du šaltinio sakiniai

“My name is Dorothy,” said the girl, “and I am going to the Emerald City, to ask the Great Oz to send me back to Kansas.” “Do you think,” he asked, “if I go to the Emerald City with you, that Oz would give me some brains?”

## T5: sugeneruotas tekstas

the Scarecrow was set down on the ground and stuffed with straw. the figure was lifted off the pole, for being stuffed with straw. the scarecrow said he feels like a new man.

## Faktų patikra

|Fact|Lead2|Embedding|T5|
|---|---|---|---|
|Dorotė nukelia Kaliausę nuo kuolo.|Ne|Ne|Dalinai: nukėlimas yra, Dorotė neįvardyta.|
|Dorotė nori grįžti į Kanzasą.|Ne|Taip|Ne|
|Kaliausė nori smegenų.|Ne|Taip|Ne|

[Pilnas pavyzdys ir ilgio eksperimentas](worked_lt.html)


Embeddingų modelis:MiniLM384D;normalizuotas sakinių vidurkis ir kosinusas. Atrinktų sakinių balai:0.7408 ir0.7690; nukėlimo sakinys0.5206. Šįkart atrinkti tie patys sakiniai kaip buvusiame TF-IDF variante. T5 – encoderio ir decoderio tekstą generuojantis modelis;jo nemokome šiame darbe.
