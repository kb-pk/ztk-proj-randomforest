# Projekt 2: Klasyfikacja rodzin szyfrów blokowych na podstawie cech statystycznych i Random Forest 


## **Plan Prac (DO USUNIĘCIA)** 

| **Co?**                                         | **Kto?** | **Zrobione** |
| ----------------------------------------------- | -------- | ------------ |
| Szablon sprawozdania                            | MG       | TAK          |
| Kickstart i repo                                | KB       | TAK          |
| Rozdziały wstępne 1, 2, 3                       |          |              |
| Generowanie szyfrogramów (i rozdział 4)         | KB       |              |
| Ekstrakcja cech statystycznych (i rozdział 5)   | MG       | TAK          |
| Metoda klasyfikacji szyfrów (i rozdział 6)      | MG       | TAK          |
| Moduł przeprowadzania eksperymentów (7.2 - 7.4) | MG       | TAK          |
| Wyniki i omówienie (7.1, 7.5, 7.6)              |          |              |
| Podsumowanie + streszczenie                     |          |              |



## **Streszczenie** 

- 4–6 zdań na cały projekt: jaki problem rozwiązujemy, jaką metodą, na jakich danych, jaki wynik (Accuracy) i jaki główny wniosek. 

- Pisać na końcu, gdy znane są wyniki. 

- Słowa kluczowe: klasyfikacja szyfrów, cechy statystyczne, Random Forest, AES, DES, 3DES, RC4, atak COA. 

## **1. Wstęp teoretyczny** 

Rozdział daje czytelnikowi podstawy potrzebne do zrozumienia reszty sprawozdania. Krótko, tylko to, czego używamy dalej. 

### **1.1. Szyfrowanie symetryczne** 

- Czym jest szyfr symetryczny: ten sam klucz do szyfrowania i odszyfrowania. 

- Różnica między szyfrem blokowym (AES, DES, 3DES) a strumieniowym (RC4). 

- Czym jest runda: ten sam zestaw operacji powtarzany wiele razy. Im mniej rund, tym łatwiej znaleźć w szyfrogramie ślady. 

- Czym jest tryb pracy szyfru blokowego (np. ECB, CBC) i wektor IV – tylko w zakresie, którego używamy. 

### **1.2. Dlaczego szyfrogramy można rozróżnić** 

- Dobry szyfr daje wynik, który wygląda jak losowe bajty. 

- Ślady mogą jednak zostać, np. przez zmniejszoną liczbę rund, rozmiar bloku (8 lub 16 bajtów) albo powtarzające się bloki w trybie ECB. 

- Te ślady próbujemy złapać cechami statystycznymi. 

### **1.3. Uczenie maszynowe i Random Forest** 

- Czym jest klasyfikacja: model uczy się na przykładach z etykietą i potem przypisuje etykietę nowym danym. 

- Drzewo decyzyjne: seria prostych pytań o wartości cech. 

- Random Forest: wiele drzew, każde uczone na trochę innych danych; wynik to głosowanie drzew. 

- Dlaczego Random Forest: prosty w użyciu, szybki, mało wrażliwy na skalę cech, pokazuje, które cechy były najważniejsze. 

## **2. Cel i zakres** 

### **2.1. Cel projektu** 

- Jedno–dwa zdania, np.: zbudować program, który na podstawie cech statystycznych szyfrogramu rozpozna, czy dane zaszyfrowano AES, DES, 3DES czy RC4. 

Mierzalne kryterium sukcesu opisano w punkcie 3.4. 

### **2.2. Zakres** 

- Co robimy: 4 szyfry, dane generowane w Pythonie, cechy statystyczne, model Random Forest (scikit-learn), ocena metrykami. 

- Liczbę rund AES, DES i 3DES można łatwo zmienić, dzięki czemu sprawdzamy, jak liczba rund wpływa na dokładność modelu. 

- Czego nie robimy: odzyskiwania klucza, odszyfrowania treści, analizy prawdziwego ruchu sieciowego. 

### **2.3. Scenariusz użycia** 

- Krótki przykład z wymagań: automatyczne rozpoznawanie algorytmu w systemach przechwytujących i analizujących ruch sieciowy w centrum SOC. 

### **2.4. Budowa projektu** 

Projekt to jedno repozytorium z plikiem README.md (ogólny opis) i requirements.txt (lista bibliotek). Każdy moduł jest opisany w osobnym rozdziale: 

|Moduł|Co robi|Rozdział|
|---|---|---|
|Generowanie szyfrogramów|Tworzy zbiór szyfrogramów AES, DES, 3DES, RC4 z<br>wybraną liczbą rund|4|
|Ekstrakcja cech|Zamienia każdy szyfrogram na wektor liczb (cech)|5|
|Rozpoznawanie algorytmu|Przygotowanie danych, trening modelu, klasyfikacja|6|
|Testy i eksperymenty|Liczy metryki (Accuracy, macierz pomyłek) i robi<br>wykresy|7|



• Dane przechodzą kolejno przez moduły: szyfrogramy → cechy → model → wyniki. 

## **3. Formalny model zagrożeń** 

Rozdział opisuje, kim jest przeciwnik i co może zrobić. Wymagania prowadzącego podają 4 obowiązkowe elementy – każdy ma swój podrozdział. 

### **3.1. Profil przeciwnika** 

- Przeciwnik bierny (Passive Eavesdropper): tylko obserwuje szyfrogramy, niczego nie zmienia i nie wysyła zapytań. 

- Cel przeciwnika: ustalić, jakim algorytmem zaszyfrowano dane (nie: odczytać treść). 

### **3.2. Dostęp przeciwnika** 

- Atak tylko na szyfrogramie (COA – Ciphertext-Only Attack). 

- Przeciwnik ma bloki szyfrogramu. Nie zna klucza ani tekstu jawnego. 

- Dopisać, co dokładnie dostaje: długość próbki w bajtach, czy widzi IV, czy wie o trybie pracy. [DO UZUPEŁNIENIA] 

### **3.3. Zasada Kerckhoffsa** 

- Jawne są wszystkie algorytmy, których mógł użyć nadawca (AES, DES, 3DES, RC4), i ich budowa. Jawna jest też nasza metoda: lista cech, model Random Forest i kod. 

- Przeciwnik nie wie, którego z tych algorytmów użyto dla konkretnego przechwyconego szyfrogramu. Właśnie to ustala klasyfikator. 

- Tajny jest tylko klucz. Nawet po poprawnym rozpoznaniu algorytmu treść wiadomości pozostaje bezpieczna. 

### **3.4. Kryterium sukcesu ataku** 

- Atak uznajemy za udany, gdy Accuracy > 88% przy odróżnianiu AES ze zmniejszoną liczbą rund od DES (wymaganie prowadzącego). 

- Dodatkowo podajemy wynik dla wszystkich 4 szyfrów naraz (bez progu, jako informacja). 

- Wynik sprawdzamy na zbiorze testowym, którego model nie widział w czasie treningu. 

### **3.5. Założenia i ograniczenia** 

- Lista uproszczeń, np.: dane generowane, a nie z prawdziwej sieci; jeden rodzaj tekstu jawnego; stała długość próbki. [DO UZUPEŁNIENIA] 

## **4. Opis wykrywanych szyfrów** 

Rozdział opisuje 4 szyfry, które model ma rozpoznawać, oraz moduł, który generuje dane. Na początku tabela z podstawowymi parametrami. Liczba rund w tabeli to pełna liczba według standardu – w projekcie można ją zmieniać (punkt 4.5): 

|Szyfr|Rodzaj|Blok|Klucz|Pełna liczba rund|
|---|---|---|---|---|
|AES|blokowy|128 bitów|128 / 192 / 256 bitów|10 / 12 / 14|
|DES|blokowy|64 bity|56 bitów|16|
|3DES|blokowy|64 bity|112 / 168 bitów|3 × 16|
|RC4|strumieniowy|brak|40–2048 bitów|brak rund|



### **4.1. AES** 

- Krótki opis budowy (sieć podstawień i permutacji, operacje w jednej rundzie). 

- Wersja i długość klucza użyta w projekcie. [DO UZUPEŁNIENIA] 

### **4.2. DES** 

- Krótki opis budowy (sieć Feistela, 16 rund). 

- Dlaczego dziś jest uznany za słaby (krótki klucz). 

### **4.3. 3DES** 

- Jak działa: trzy razy DES (szyfrowanie–odszyfrowanie–szyfrowanie). 

- Uwaga do eksperymentów: ma ten sam rozmiar bloku co DES, więc może być trudny do odróżnienia od DES. 

### **4.4. RC4** 

- Krótki opis: szyfr strumieniowy, generuje ciąg bajtów łączony z tekstem przez XOR. 

- Wyjaśnić, dlaczego jest w zestawie, choć temat mówi o szyfrach blokowych (np. jako przykład innego typu szyfru). 

- Znane słabości (np. pierwsze bajty strumienia nie są w pełni losowe). 

### **4.5. Konfigurowalna liczba rund** 

- Liczba rund AES, DES i 3DES to zwykły parametr, który zmienia się bez zmian w kodzie (np. w pliku config.json albo argumentem przy uruchomieniu, np. --aes-rounds 4). 

- Domyślnie pełna liczba rund (AES 10, DES 16, 3DES 3 × 16). Dozwolony zakres: od 1 do pełnej. 

- PyCryptodome nie pozwala zmieniać liczby rund. Dlatego AES i DES (a przez to 3DES) piszemy sami w prostej wersji w Pythonie. PyCryptodome służy do sprawdzenia: przy pełnej liczbie rund nasz wynik musi być taki sam. 

- 3DES: opisać, jak zmniejszamy rundy (najprościej: ta sama liczba rund w każdym z 3 kroków DES). [DO UZUPEŁNIENIA] 

- RC4 nie ma rund, więc we wszystkich eksperymentach działa tak samo. 

- Liczba rund jest zapisywana razem z każdą próbką, żeby w eksperymentach łatwo wybrać dane dla danej liczby rund. 

### **4.6. Moduł generowania szyfrogramów** 

- Jakie teksty jawne szyfrujemy (np. losowe bajty, zwykły tekst, zera) i dlaczego. 

- Klucze: losowe, nowy klucz dla każdej próbki lub co ustaloną liczbę próbek. 

- Tryb pracy i IV (np. ECB lub CBC). 

- Liczba próbek na każdy szyfr i długość jednej próbki w bajtach. 

- Wszystkie ustawienia w jednym miejscu (np. config.json): liczba rund dla każdego szyfru, liczba próbek, długość próbki, seed. Jedno uruchomienie może wygenerować dane dla listy liczby rund, np. [1, 2, 3, 4, 10]. 

- Format zapisu danych (np. pliki .bin lub CSV) i stały seed, aby wyniki dało się powtórzyć. 

## **5. Opis ekstrakcji cech statystycznych** 

Rozdział opisuje, jakie liczby (cechy) wyliczamy z każdego szyfrogramu i jak działa moduł, który je liczy. Model Random Forest nie widzi samych bajtów szyfrogramu – dostaje tylko wektor 9 liczb, który streszcza jego właściwości statystyczne.

### **5.1. Lista cech** 

Trzy pierwsze cechy wymienia opis projektu. Pozostałe dodaliśmy, bo są proste do policzenia i mogą wykryć ślady, których pierwsze trzy nie widzą (np. rozmiar bloku).

| **Cecha**                        | **Kolumna w CSV**                         | **Co mierzy**                                                           | **Wzór**                                                 | **Źródło**                 |
| -------------------------------- | ----------------------------------------- | ----------------------------------------------------------------------- | -------------------------------------------------------- | -------------------------- |
| Entropia Shannona                | entropy                                   | Jak równo rozkładają się wartości bajtów (0–8 bitów na bajt)            | H = −Σ p_i · log2(p_i)                                   | wymagania                  |
| Autokorelacja                    | autocorr_1,<br>autocorr_8,<br>autocorr_16 | Podobieństwo ciągu bajtów do jego kopii przesuniętej o 1, 8 i 16 bajtów | współczynnik korelacji Pearsona między x\[i\] i x\[i+k\] | wymagania                  |
| Test monobitowy                  | monobit                                   | Czy zer i jedynek jest mniej więcej tyle samo                           | \|liczba jedynek − liczba zer\| / √N                     | wymagania, NIST SP 800-22  |
| Test chi-kwadrat bajtów          | chi2                                      | Czy wszystkie 256 wartości bajtu pojawiają się równie często            | Σ (O_i − n/256)² / (n/256)                               | propozycja                 |
| Test serii (runs)                | runs                                      | Liczba ciągów takich samych bitów z rzędu, podzielona przez długość     | liczba serii / N                                         | propozycja, NIST SP 800-22 |
| Powtórzenia bloków 8 i 16 bajtów | dup_blocks_8,<br>dup_blocks_16            | Jaka część bloków się powtarza (zdradza rozmiar bloku i tryb ECB)       | 1 − liczba różnych bloków / liczba bloków                | propozycja                 |

Oznaczenia: n – długość próbki w bajtach, N = 8n – długość w bitach, x – ciąg wartości bajtów (0–255), p_i – udział bajtu o wartości i w próbce, O_i – liczba wystąpień bajtu o wartości i.

Przesunięcia 8 i 16 bajtów w autokorelacji oraz rozmiary bloków 8 i 16 bajtów zostały wybrane celowo, są to rozmiary bloku DES/3DES (64 bity) i AES (128 bitów). Jeżeli szyfr zostawia ślady swojej budowy, najłatwiej znaleźć je właśnie w odstępach równych rozmiarowi bloku.

Razem jest to 9 cech. Wartości, których należy się spodziewać dla w pełni losowych danych, podano w punkcie 5.3.

### **5.2. Moduł ekstrakcji cech** 

Wejście modułu to jeden szyfrogram (bajty). Wyjście to słownik 9 cech, czyli jeden wiersz tabeli. Ta sama funkcja (extract_features) liczy cechy danych treningowych i nowego szyfrogramu do rozpoznania.

Pliki modułu (katalog features/):

- features.py - Zawiera funkcje cech oraz metodę extract_features() i listę nazw cech FEATURE_NAMES
- dataset.py - zamienia kryptogramy z generatora na tabelę (build_dataset())
- plots.py - odpowiada za wykresy pudełkowe do punktu 5.3 (plot_feature_boxplots())

Cechy modułu:

- Bierze obiekty Cryptogram prosto z generatora (rozdział 4), bez plików pośrednich. Z każdego obiektu liczy cechy szyfrogramu i dopisuje do wiersza nazwę szyfru, liczbę rund i tryb pracy.
- Format pliku CSV (data/features.csv) z cechami wygląda następująco: Najpierw 9 kolumn cech, a na końcu 3 kolumny opisu: cipher (nazwa szyfru – etykieta dla modelu), rounds (liczba rund) i mode (tryb pracy, puste dla RC4). Liczba rund i tryb służą tylko do wyboru danych w eksperymentach – nie są cechami dla modelu. Przykładowy wiersz:

entropy,chi2,monobit,runs,autocorr_1,autocorr_8,autocorr_16,dup_blocks_8,dup_blocks_16,cipher,rounds,mode  
7.9568,242.25,0.0663,0.5040,0.0135,-0.0086,-0.0074,0.0,0.0,AES,10,CBC

- Długość próbki do analizy cech wynosiła 4096 bajtów, ponieważ entropia i test chi-kwadrat porównują liczności 256 możliwych wartości bajtu, więc próbka musi mieć dużo więcej niż 256 bajtów.

### **5.3. Wstępna analiza cech** 

Do analizy wykorzystano 800 próbek – po 200 dla AES (10 rund), DES (16 rund), 3DES (3 × 16 rund) i RC4. Każda próbka ma 4096 bajtów, tryb pracy to CBC, seed = 123. I co okazało się ważne tekst jawny to losowe bajty.

Poniżej tabela z wynikami w formie średnich wartości cech +- odchylenie standardowe, dla szyfrów, oraz teoretyczne wartości w przypadku losowych danych:

| **Cecha**     | **AES**         | **DES**         | **3DES**        | **RC4**         | **Teoria dla losowych danych** |
| ------------- | --------------- | --------------- | --------------- | --------------- | ------------------------------ |
| entropy       | 7,9547 ± 0,0037 | 7,9545 ± 0,0039 | 7,9545 ± 0,0036 | 7,9544 ± 0,0039 | ≈ 7,955 \*                     |
| chi2          | 254,6 ± 20,7    | 255,2 ± 22,5    | 255,5 ± 20,3    | 255,8 ± 22,1    | 255 ± 22,6                     |
| monobit       | 0,82 ± 0,60     | 0,82 ± 0,63     | 0,84 ± 0,65     | 0,80 ± 0,63     | 0,80 ± 0,60                    |
| runs          | 0,4999 ± 0,0027 | 0,5002 ± 0,0027 | 0,4996 ± 0,0030 | 0,5000 ± 0,0028 | 0,5 ± 0,0028                   |
| autocorr_1    | −0,0003 ± 0,015 | −0,0009 ± 0,015 | 0,0014 ± 0,014  | 0,0013 ± 0,016  | 0 ± 0,016                      |
| autocorr_8    | −0,0017 ± 0,017 | −0,0001 ± 0,017 | 0,0003 ± 0,016  | 0,0004 ± 0,016  | 0 ± 0,016                      |
| autocorr_16   | −0,0011 ± 0,016 | −0,0010 ± 0,016 | 0,0005 ± 0,016  | 0,0005 ± 0,016  | 0 ± 0,016                      |
| dup_blocks_8  | 0               | 0               | 0               | 0               | ≈ 0                            |
| dup_blocks_16 | 0               | 0               | 0               | 0               | ≈ 0                            |

Od razu w oczy rzuca się, że średnie wartości są bardzo bliskie sobie, oraz bardzo bliskie wartością jakie powinny uzyskać losowe dane, widać to też na wykresach pudełkowych:

|||
|---|---|
|![entropy](img/cechy_losowy_tekst/boxplot_entropy.png)|![chi2](img/cechy_losowy_tekst/boxplot_chi2.png)|
|![monobit](img/cechy_losowy_tekst/boxplot_monobit.png)|![runs](img/cechy_losowy_tekst/boxplot_runs.png)|
|![autocorr_1](img/cechy_losowy_tekst/boxplot_autocorr_1.png)|![autocorr_8](img/cechy_losowy_tekst/boxplot_autocorr_8.png)|
|![autocorr_16](img/cechy_losowy_tekst/boxplot_autocorr_16.png)|![dup_blocks_8](img/cechy_losowy_tekst/boxplot_dup_blocks_8.png)|
|![dup_blocks_16](img/cechy_losowy_tekst/boxplot_dup_blocks_16.png)||

ak widać żadna cecha nie różni szyfrów. Pudełka wszystkich czterech szyfrów prawie całkowicie się pokrywają. Różnice średnich między szyframi są wielokrotnie mniejsze niż rozrzut wewnątrz jednego szyfru (np. dla chi2 średnie różnią się o ok. 1, a odchylenie standardowe to ok. 21). Dodatkowo wszystkie wartości zgadzają się z wartościami teoretycznymi dla w pełni losowych danych. Szyfrogram każdego z czterech szyfrów jest więc, z punktu widzenia tych cech, nieodróżnialny od losowego ciągu bajtów.

Po analizie i poszukaniu przyczyn okazuje się, że przyczyną jest to, co szyfrujemy, a nie cechy, lub jakieś błędy. Skoro tekst jawny to losowe bajty, to jego zaszyfrowana wersja również jest losowa.

- Szyfr blokowy z ustalonym kluczem jest permutacją bloków – każdy blok wejściowy zamienia na inny, bez powtórzeń. Losowy blok na wejściu daje więc losowy blok na wyjściu, niezależnie od budowy szyfru i liczby rund.
- Z kolei RC4 łączy tekst jawny ze strumieniem klucza operacją XOR. Losowy tekst jawny połączony XOR z dowolnym strumieniem daje losowy wynik, nawet jeśli sam strumień ma jakieś słabości.

Tak więc przy losowym tekście jawnym nie da się wystarczająco dobrze rozróżniać szyfrogramów na podstawie cech statystycznych, bo model Random Forest trenowany na takich danych mógłby tylko zgadywać. Dlatego został zmieniony sposób generowania tekstu jawnego na tekst o określonej strukturze, oraz została potwórzona analiza.

### **5.4. Wstępna analiza cech – tekst jawny nielosowy**

Aby sprawdzić, czy szyfry zostawiają ślady przy danych, które nie są losowe, generator dostał możliwość wyboru źródła tekstu jawnego (szczegóły w rozdziale 4). Obok losowych bajtów może on brać fragment wybranego pliku: dla każdej próbki losowane jest miejsce w pliku, od którego pobiera się 4096 bajtów. Pliki leżą w folderze plaintexts/. Poniżej ich właściwości przed zaszyfrowaniem (średnie z kolejnych fragmentów po 4096 bajtów):

| **Źródło** | **Plik**            | **Rozmiar** | **Entropia** | **chi2** | **dup_blocks_8** | **dup_blocks_16** | **Uwagi**                                  |
| ---------- | ------------------- | ----------- | ------------ | -------- | ---------------- | ----------------- | ------------------------------------------ |
| txt        | lorem_ipsum.txt     | 59 KB       | 4,25         | 67 625   | 0,039            | 0,001             | zwykły tekst                               |
| csv        | features_sample.csv | 113 KB      | 3,83         | 80 927   | 0,059            | 0,012             | tabela liczb (tekst)                       |
| docx       | formatted_word.docx | 82 KB       | 7,38         | 36 591   | 0,077            | 0,073             | dokument Word, w środku archiwum ZIP       |
| pdf        | pdf_file.pdf        | 508 KB      | 7,62         | 11 165   | 0,049            | 0,024             | większość treści skompresowana             |
| png        | boxplot_entropy.png | 17 KB       | 7,67         | 6 647    | 0,023            | 0,016             | obraz, skompresowany                       |

Jak widać w wynikach pliki txt i csv to zwykły tekst o niskiej entropii. Pliki docx, pdf i png są w dużej części skompresowane, więc już przed szyfrowaniem przypominają losowe bajty, choć zawierają powtarzające się fragmenty.

Do analizy wygenerowano 4800 próbek: 2 tryby pracy (CBC i ECB) × 6 źródeł tekstu jawnego (losowe bajty i 5 plików) × 4 szyfry × 100 próbek. Każda próbka ma 4096 bajtów, wszystkie szyfry mają pełną liczbę rund, seed = 123. Źródło tekstu jawnego zapisywane jest w dodatkowej kolumnie plaintext pliku CSV (tak jak rounds i mode nie jest to cecha dla modelu).

#### Tryb CBC

W trybie CBC zmiana tekstu jawnego niewiele zmieniła. Dla wszystkich sześciu źródeł i wszystkich szyfrów średnie cechy są wciąż podobne jak dla losowych bajtów w punkcie 5.3, troszkę większe różnice między wynikami mogą wynikać z mniejszej ilości próbek z których wyciągana jest średnia niż w pukcie 5.3. Przykład dla tekstu lorem ipsum: 

![txt CBC chi2](img/cechy_nielosowy_tekst/txt_CBC_boxplot_chi2.png)


#### Tryb ECB

W trybie ECB każdy blok jest szyfrowany osobno, tym samym kluczem. Dwa takie same bloki tekstu jawnego dają więc dwa takie same bloki szyfrogramu. Poniżej średnie wybranych cech:

| **Źródło** | **Szyfr** | **Entropia** | **chi2** | **dup_blocks_8** | **dup_blocks_16** | **Próbki z powtórzeniami** |
| ---------- | --------- | ------------ | -------- | ---------------- | ----------------- | -------------------------- |
| losowe     | wszystkie | 7,954–7,955  | 252–257  | 0                | 0                 | 0%                         |
| txt        | AES       | 7,955        | 255      | 0,002            | 0,002             | 16%                        |
| txt        | DES       | 7,952        | 272      | 0,037            | 0,002             | 100%                       |
| txt        | 3DES      | 7,951        | 278      | 0,040            | 0,002             | 100%                       |
| csv        | AES       | 7,953        | 263      | 0,011            | 0,011             | 93%                        |
| csv        | DES       | 7,947        | 302      | 0,058            | 0,011             | 100%                       |
| csv        | 3DES      | 7,945        | 309      | 0,059            | 0,013             | 100%                       |
| docx       | AES       | 7,758        | 2 985    | 0,085            | 0,085             | 28%                        |
| docx       | DES       | 7,771        | 3 736    | 0,066            | 0,060             | 24%                        |
| docx       | 3DES      | 7,764        | 3 913    | 0,068            | 0,063             | 31%                        |
| pdf        | AES       | 7,934        | 458      | 0,023            | 0,023             | 16%                        |
| pdf        | DES       | 7,937        | 413      | 0,028            | 0,015             | 23%                        |
| pdf        | 3DES      | 7,905        | 928      | 0,048            | 0,025             | 40%                        |
| png        | AES       | 7,953        | 265      | 0,017            | 0,017             | 75%                        |
| png        | DES       | 7,952        | 267      | 0,022            | 0,017             | 76%                        |
| png        | 3DES      | 7,953        | 266      | 0,025            | 0,019             | 85%                        |
| wszystkie  | RC4       | 7,954–7,955  | 252–256  | 0                | 0                 | 0%                         |


|||
|---|---|
|![txt ECB dup_blocks_8](img/cechy_nielosowy_tekst/txt_ECB_boxplot_dup_blocks_8.png)|![txt ECB dup_blocks_16](img/cechy_nielosowy_tekst/txt_ECB_boxplot_dup_blocks_16.png)|
|![csv ECB dup_blocks_8](img/cechy_nielosowy_tekst/csv_ECB_boxplot_dup_blocks_8.png)|![txt ECB chi2](img/cechy_nielosowy_tekst/txt_ECB_boxplot_chi2.png)|
|![docx ECB entropy](img/cechy_nielosowy_tekst/docx_ECB_boxplot_entropy.png)|![png ECB dup_blocks_8](img/cechy_nielosowy_tekst/png_ECB_boxplot_dup_blocks_8.png)|

Co można zatem zaobserwować:

- Wartości dup_blocks w szyfrogramie są prawie takie same jak w samym pliku (np. txt: 0,039 w pliku i 0,037 w szyfrogramie DES dla bloków 8-bajtowych). Szyfr w trybie ECB raczej przenosi powtórzenia z tekstu jawnego do szyfrogramu.
- Dla ECB powtórzenia bloków zdradzają rozmiar bloku. Dla tekstu niekompresowanego (txt i csv) dup_blocks_8 > dup_blocks_16 w 100% próbek DES i 3DES i w 0% próbek AES, więc na tych danych AES daje się całkowicie oddzielić od DES.
- docx i pdf zachowują się dwojako. Większość próbek wygląda losowo (mediana entropii dla docx to 7,95), ale część fragmentów pliku jest silnie powtarzalna – wtedy entropia spada nawet do ok. 5,9, a chi2 zauważalnie rośnie. Stąd bardzo duży rozrzut tych cech (widoczny na wykresie entropii jako wiele wartości odstających).
- RC4 zawsze wygląda losowo. Nie używa on trybu pracy, a tekst jawny łączy XOR ze strumieniem klucza, który nie powtarza się co blok. Dlatego dla każdego źródła wszystkie cechy RC4 są takie jak dla losowych danych.
- Niestety DES i 3DES są nieodróżnialne. Mają ten sam rozmiar bloku, a to, które bloki się powtarzają, zależy tylko od tekstu jawnego. Ich cechy różnią się tylko w granicach losowego rozrzutu.

Co za tym idzie format danych ma duży wpływ na to, czy szyfry da się rozróżnić, a przy pełnej liczbie rund cechy statystyczne nie widzą budowy samych szyfrów. Do tego w trybie CBC szyfrogramy są nieodróżnialne od losowych danych, więc klasyfikator będzie miał duże trudności w części przypadków.

## **6. Implementacja metody klasyfikacji** 

Rozdział opisuje moduł rozpoznawania algorytmu: przygotowanie danych, trening modelu Random Forest i użycie go do rozpoznania nowego szyfrogramu. Moduł nie generuje danych sam – czyta plik data/features.csv przygotowany przez moduł ekstrakcji cech (rozdział 5).

### **6.1. Przygotowanie danych (preprocessing)** 

Przygotowanie danych składa się z trzech kroków:

1. Wczytanie pliku CSV z cechami (funkcja load_features()).
2. Sprawdzenie danych (funkcja clean()). Plik musi zawierać wszystkie 9 kolumn cech oraz kolumnę cipher z nazwą szyfru, a w cechach nie może być braków ani wartości nieskończonych. Jeśli któryś z tych warunków nie jest spełniony, program zgłasza błąd zamiast trenować model na złych danych. W obecnych danych nie znaleziono braków ani błędnych wartości.
3. Podział na zbiór treningowy i testowy (funkcja split()) w proporcji 80/20, ze stałym seedem = 123. Podział jest warstwowy (stratified), tzn. w obu częściach udział każdego szyfru jest taki sam jak w całych danych.

Podczas sprawdzania danych okazało się, że część wierszy się powtarza. RC4 nie korzysta z trybu pracy, więc przy tym samym seedzie przebieg z trybem CBC i przebieg z trybem ECB dały dokładnie te same 600 próbek RC4. Gdyby zostawić oba egzemplarze, ta sama próbka mogłaby trafić jednocześnie do zbioru treningowego i testowego, a model „rozpoznawałby” ją tylko dlatego, że już ją widział, co zawyżyłoby wynik. Dlatego funkcja clean() usuwa wiersze o identycznych cechach. Z 4800 próbek zostaje 4200: po 1200 dla AES, DES i 3DES oraz 600 dla RC4.

Do modelu trafia tylko 9 kolumn cech. Kolumny rounds, mode i plaintext służą jedynie do wyboru danych w eksperymentach, a cipher jest etykietą, którą model ma przewidzieć.

Dwa kroki często spotykane w uczeniu maszynowym nie są tu potrzebne:

- Zamiana nazw szyfrów na liczby – biblioteka scikit-learn przyjmuje etykiety w postaci tekstu (np. "AES") i sama zamienia je wewnętrznie na liczby.
- Skalowanie cech – drzewo decyzyjne w każdym węźle porównuje jedną cechę z progiem (np. dup_blocks_8 > 0,01). Wynik takiego porównania nie zależy od skali cechy, więc to, że chi2 przyjmuje wartości rzędu setek, a runs około 0,5, nie ma znaczenia.

### **6.2. Model Random Forest** 

Model to klasa RandomForestClassifier z biblioteki scikit-learn. Hiperparametry dobrano metodą przeszukiwania siatki (GridSearchCV) z 5-krotną walidacją krzyżową:

- Zbiór treningowy dzielony jest na 5 części. Dla każdej kombinacji hiperparametrów model trenowany jest 5 razy – za każdym razem na 4 częściach, a sprawdzany na piątej. Miarą jest średnia accuracy z tych 5 prób.
- Wybierana jest kombinacja z najwyższą średnią, a model z tymi hiperparametrami trenowany jest ponownie na całym zbiorze treningowym.
- Zbiór testowy nie bierze udziału w doborze hiperparametrów. Używany jest tylko raz, na końcu, do oceny gotowego modelu. Gdyby hiperparametry wybierać na podstawie wyniku na zbiorze testowym, ten wynik byłby zawyżony.

Sprawdzono 18 kombinacji (2 × 3 × 3), czyli 90 treningów, co trwa poniżej minuty:

| **Hiperparametr** | **Co oznacza**                                              | **Sprawdzane wartości** | **Wybrana wartość** |
| ----------------- | ----------------------------------------------------------- | ----------------------- | ------------------- |
| n_estimators      | liczba drzew w lesie                                        | 100, 300                | 300                 |
| max_depth         | maksymalna głębokość drzewa (None – bez ograniczenia)       | None, 10, 20            | 10                  |
| min_samples_leaf  | minimalna liczba próbek w liściu                            | 1, 3, 5                 | 1                   |
| random_state      | seed                                                        | –                       | 123                 |

Pozostałe hiperparametry mają wartości domyślne biblioteki, m.in. max_features = √9 = 3, czyli w każdym węźle drzewo wybiera najlepszy podział spośród 3 losowo wybranych cech.

Wybrane wartości dotyczą obecnych danych (pełna liczba rund, wszystkie tryby i źródła tekstu jawnego). Średnia accuracy w walidacji krzyżowej wynosiła od 0,329 do 0,346 dla wszystkich kombinacji, więc różnice między nimi są mniejsze niż rozrzut między częściami walidacji (odchylenie standardowe ok. 0,01). Na tych danych dobór hiperparametrów ma więc niewielkie znaczenie – model ma po prostu mało informacji, bo większość próbek wygląda jak losowe dane (punkt 5.4). Dla danych ze zmniejszoną liczbą rund wybór może być inny, dlatego funkcję treningu można uruchomić z inną siatką albo bez strojenia (z wartościami domyślnymi), co przyspiesza eksperymenty wymagające wielu treningów.

Po treningu funkcja evaluate() liczy na zbiorze testowym accuracy, precision, recall i F1 dla każdego szyfru, macierz pomyłek oraz ważność cech (feature importance). Wyniki i ich omówienie znajdują się w rozdziale 7.

### **6.3. Klasyfikacja nowego szyfrogramu** 

Wytrenowany model zapisywany jest do pliku models/rf.joblib za pomocą biblioteki joblib (funkcje save_model() i load_model()). Dzięki temu do rozpoznania nowego szyfrogramu nie trzeba ponownie trenować modelu.

Funkcja classify(model, szyfrogram) przyjmuje bajty jednego szyfrogramu, liczy z nich 9 cech tą samą funkcją extract_features(), która posłużyła do przygotowania danych treningowych, i zwraca nazwę szyfru, np. "AES". Użycie tej samej funkcji gwarantuje, że model dostaje cechy policzone dokładnie w ten sam sposób, co podczas treningu.

Na przykład dla czterech nowych szyfrogramów (tryb ECB, tekst lorem ipsum, pełna liczba rund, seed = 999, czyli inny niż w danych treningowych) model rozpoznał poprawnie AES, natomiast zamienił miejscami DES i 3DES, a RC4 wskazał jako AES. Jest to zgodne z analizą z punktu 5.4: przy pełnej liczbie rund w trybie ECB widać rozmiar bloku, ale DES i 3DES mają ten sam rozmiar bloku, a RC4 wygląda jak losowe dane.

### **6.4. Opis kodu** 

Moduł znajduje się w katalogu classifier/:

- preprocessing.py – wczytanie i sprawdzenie danych, usunięcie duplikatów, podział na zbiór treningowy i testowy (load_features(), clean(), split()),
- model.py – trening ze strojeniem hiperparametrów, ocena, zapis i odczyt modelu, rozpoznanie nowego szyfrogramu (train_model(), evaluate(), save_model(), load_model(), classify()).

Skrypt train.py w głównym katalogu przeprowadza cały proces: wczytuje dane, dzieli je, stroi i trenuje model, wypisuje wyniki, zapisuje model i na koniec rozpoznaje kilka nowych szyfrogramów jako pokaz.

Cały proces uruchamia się dwoma poleceniami:

1. python main.py – generuje szyfrogramy, liczy cechy i zapisuje je do data/features.csv (ok. 15 minut),
2. python train.py – trenuje model, wypisuje wyniki i zapisuje model do models/rf.joblib (ok. 1 minuty).

## **7. Eksperymenty i wyniki** 

Rozdział opisuje moduł eksperymentów: jakie eksperymenty przeprowadzono, na jakich danych, jak liczono metryki i jak rozumiemy grupę kontrolną. Moduł korzysta z gotowych modułów generowania szyfrogramów (rozdział 4), ekstrakcji cech (rozdział 5) i klasyfikacji (rozdział 6), nie zmieniając ich.

### **7.1. Środowisko** 

- Sprzęt / Google Colab, wersja Pythona i bibliotek (z requirements.txt), użyty seed. 

### **7.2. Plan eksperymentów** 

| **Nr** | **Co sprawdzamy**                    | **Klasy**                | **Ustawienia**                                                                                                                                  |
| ------ | ------------------------------------ | ------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| E1     | Kryterium główne                     | AES (mniej rund) vs DES  | liczba rund AES: od 1 do 10 (osobny model dla każdej wartości), DES pełny (16 rund); tryby CBC i ECB; tekst jawny txt i csv                      |
| E2     | Rozpoznanie wszystkich szyfrów       | AES, DES, 3DES, RC4      | jeden zbiór danych: dla każdej próbki losowany tryb, liczba rund (od 1 do pełnej) i format tekstu jawnego, zarówno w treningu, jak i w teście     |
| E3     | Wpływ formatu danych na dokładność   | AES, DES, 3DES, RC4      | 6 formatów tekstu jawnego (losowe bajty, txt, csv, docx, pdf, png), osobny model dla każdego formatu i trybu; losowa liczba rund                 |
| E4     | Wpływ liczby rund na dokładność      | AES, DES, 3DES, RC4      | liczba rund jednego szyfru od 1 do pełnej, pozostałe pełne; dla każdej wartości osobny trening i test; tryby CBC i ECB; tekst jawny txt i csv     |

Każda próbka ma 4096 bajtów, a szyfry mają pełną liczbę rund AES 10, DES 16, 3DES 3 × 16, chyba że eksperyment zmienia ją celowo. W 3DES zmniejszona liczba rund oznacza tę samą liczbę rund w każdym z trzech kroków DES. RC4 nie ma rund, więc we wszystkich eksperymentach działa tak samo.

Dane do eksperymentów generowane są w trzech zbiorach:

| **Plik**                          | **Zawartość**                                                                                                                       | **Liczba próbek** | **Eksperyment** |
| --------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------- | ----------------- | --------------- |
| rounds.csv                        | każda liczba rund każdego szyfru (AES 1–10, DES 1–16, 3DES 1–16, RC4), tekst jawny txt i csv, tryby CBC i ECB, po 200 próbek na każdą kombinację | 34 400            | E1, E4          |
| random_rounds.csv                 | po 500 próbek na szyfr; tryb, liczba rund i format (jeden z 6) losowane osobno dla każdej próbki                                   | 2 000             | E2              |
| random_rounds_per_format.csv      | dla każdego z 6 formatów i każdego trybu po 200 próbek na szyfr, liczba rund losowana                                              | 9 600             | E3              |

Wszystkie eksperymenty (poza E2) liczone są osobno dla trybu CBC i ECB oraz osobno dla każdego źródła tekstu jawnego. Z analizy w punkcie 5.4 wynika, że oba tryby zachowują się zupełnie inaczej, a połączenie ich w jednym modelu ukryłoby, co każdy z nich ujawnia. E2 celowo łączy wszystko w jednym zbiorze, bo ma odpowiadać możliwie realnemu przypadkowi: przechwycony szyfrogram może pochodzić z dowolnego trybu, mieć dowolną liczbę rund i dowolny format danych. Jedynym ograniczeniem jest równa liczba próbek dla każdego szyfru.

Każdy model trenowany jest tak samo jak w rozdziale 6: sprawdzenie danych i usunięcie duplikatów, podział 80/20 z zachowaniem proporcji szyfrów, trening i ocena na zbiorze testowym. Liczba modeli i sposób doboru hiperparametrów:

| **Eksperyment** | **Liczba modeli**                        | **Próbek na model (trening / test)** | **Hiperparametry**              |
| --------------- | ---------------------------------------- | ------------------------------------ | ------------------------------- |
| E1              | 40 (10 liczb rund × 2 tryby × 2 źródła)  | 400 (320 / 80)                       | GridSearchCV (punkt 6.2)        |
| E2              | 1 + 1 model grupy kontrolnej             | 2 000 (1 600 / 400)                  | GridSearchCV                    |
| E3              | 12 (6 formatów × 2 tryby)                | 800 (640 / 160)                      | GridSearchCV                    |
| E4              | 168 ((10 + 16 + 16) × 2 tryby × 2 źródła) | 800 (640 / 160)                      | wartości domyślne scikit-learn  |

W E4 zrezygnowano ze strojenia hiperparametrów ze względu na liczbę modeli. Z punktu 6.2 wiadomo też, że na podobnych danych różnice między kombinacjami hiperparametrów są mniejsze niż losowy rozrzut wyniku.

Wyniki każdego eksperymentu zapisywane są w katalogu results/experiments/ w postaci tabel CSV i wykresów:

- E1 – accuracy w zależności od liczby rund AES (osobna linia dla każdego trybu i źródła, z zaznaczonym progiem 88%) oraz macierze pomyłek dla AES z 1 rundą,
- E2 – accuracy modelu i grupy kontrolnej, raport precision / recall / F1, macierze pomyłek, ważność cech oraz accuracy w podziale na tryb i format,
- E3 – accuracy dla każdego formatu (wykres słupkowy, osobny słupek dla każdego trybu),
- E4 – accuracy w zależności od liczby rund wybranego szyfru (osobna linia dla każdego szyfru, osobny wykres dla każdego trybu i źródła) oraz recall szyfru o zmienionej liczbie rund.

### **7.3. Metryki** 

Wszystkie metryki liczone są na zbiorze testowym, którego model nie widział w czasie treningu ani doboru hiperparametrów.

- Accuracy – jaka część próbek została dobrze rozpoznana:

  Accuracy = liczba poprawnych odpowiedzi / liczba wszystkich próbek

  Jest to główna metryka projektu – według niej oceniane jest kryterium sukcesu ataku (Accuracy > 88%, punkt 3.4). Ponieważ w każdym eksperymencie liczba próbek każdego szyfru jest taka sama, accuracy nie jest zawyżone przez przewagę jednej klasy.

- Precision (precyzja) – jaka część próbek, które model przypisał danemu szyfrowi, naprawdę pochodzi z tego szyfru: TP / (TP + FP).
- Recall (czułość) – jaką część próbek danego szyfru model rozpoznał poprawnie: TP / (TP + FN). W E4 recall szyfru o zmienionej liczbie rund pokazuje, czy właśnie ten szyfr stał się rozpoznawalny.
- F1 – średnia harmoniczna precision i recall: 2 · precision · recall / (precision + recall). Jest wysoka tylko wtedy, gdy obie są wysokie.

  Oznaczenia: TP – próbki danego szyfru rozpoznane jako ten szyfr, FP – próbki innych szyfrów rozpoznane jako ten szyfr, FN – próbki danego szyfru rozpoznane jako inny szyfr.

- Macierz pomyłek – tabela, w której wiersz to prawdziwy szyfr, a kolumna szyfr wskazany przez model. Liczby na przekątnej to poprawne odpowiedzi, a poza nią widać, które szyfry model myli z którymi (np. DES z 3DES).
- Ważność cech (feature importance) – dla każdej cechy liczona przez Random Forest jako średni spadek nieczystości (impurity) węzłów, w których drzewa używają tej cechy. Ważności wszystkich cech sumują się do 1. Pokazuje, na których cechach model najbardziej się opiera.

### **7.4. Grupa kontrolna** 

Grupa kontrolna służy do sprawdzenia, czy model faktycznie coś rozpoznaje, czy tylko zgaduje. Model, który zgaduje, przy n równolicznych klasach osiąga accuracy ok. 1/n, czyli:

- 50% w E1 (2 klasy: AES i DES),
- 25% w E2, E3 i E4 (4 klasy: AES, DES, 3DES i RC4).

Wynik modelu ma znaczenie tylko wtedy, gdy jest wyraźnie wyższy od tego poziomu. Na wykresach wszystkich eksperymentów poziom zgadywania zaznaczony jest przerywaną linią.

Sam poziom teoretyczny nie wystarcza jednak jako porównanie, bo model mógłby osiągać wynik nieco powyżej 1/n przez przypadek albo przez jakiś błąd w danych (np. tę samą próbkę w zbiorze treningowym i testowym). Dlatego jako grupę kontrolną przyjęto model wytrenowany na danych z losowo przemieszanymi etykietami:

- dane, podział na zbiór treningowy i testowy, dobór hiperparametrów i ocena są dokładnie takie same jak dla właściwego modelu,
- jedyna różnica to przemieszanie nazw szyfrów w zbiorze treningowym – każda próbka dostaje etykietę innej, losowej próbki. Zbiór testowy ma prawdziwe etykiety,
- po przemieszaniu cechy nie mają żadnego związku z etykietami, więc model nie ma się czego nauczyć i może tylko zgadywać. Jego accuracy pokazuje poziom zgadywania zmierzony w tych samych warunkach, w jakich działa właściwy model.

Za to sprawdzenie odpowiada eksperyment E2. Wybrano go, ponieważ odpowiada możliwie realnemu przypadkowi: w prawdziwym ruchu sieciowym liczby rund, tryby pracy i formaty danych są różne i nieznane, a E2 łączy je wszystkie w jednym zbiorze. W E2 trenowane są więc dwa modele na tych samych danych – właściwy i kontrolny z przemieszanymi etykietami – a porównanie ich accuracy pokazuje, ile model faktycznie rozpoznaje w takich warunkach.

### **7.5. Wyniki** 

Rysunki do wstawienia: macierz pomyłek dla E1 i E2, wykres ważności cech (feature importance) z Random Forest, wykres Accuracy od liczby rund – osobna linia dla każdego szyfru (E4). 

### **7.6. Omówienie wyników** 

- Które szyfry model rozpoznaje dobrze, a które myli (np. DES z 3DES) i dlaczego. 

- Od ilu rund model przestaje rozróżniać szyfry (wynik zbliża się do zgadywania). 

- Które cechy były najważniejsze. 

- Porównanie z grupą kontrolną. 

## **8. Podsumowanie i wnioski** 

### **8.1. Podsumowanie** 

- Co zostało zrobione (wszystkie moduły) i czy kryterium Accuracy > 88% zostało spełnione. 

### **8.2. Wnioski** 

- Co wynika z wyników dla bezpieczeństwa, np.: ile rund wystarcza, żeby szyfrogram każdego z szyfrów wyglądał jak losowe dane i przestał być rozpoznawalny. 

- Czy cechy statystyczne i Random Forest to dobre narzędzie do tego zadania. 

### **8.3. Ograniczenia** 

- Co mogło wpłynąć na wyniki: dane generowane zamiast prawdziwych, wybrany tryb pracy, wybrane cechy. 

## **Bibliografia** 

1. M. M. Alani, "Applications of Machine Learning in Cryptography: A Survey", arXiv:1206.5160, 2012. 

2. A. Rukhin et al., "A Statistical Test Suite for Random and Pseudorandom Number Generators for Cryptographic Applications", NIST SP 800-22, 2010. 

3. L. Breiman, "Random Forests", Machine Learning, vol. 45, no. 1, pp. 5–32, 2001. 

4. NIST, "Advanced Encryption Standard (AES)", FIPS 197, 2001. 

5. NIST, "Data Encryption Standard (DES)", FIPS 46-3, 1999. 

6. PyCryptodome – dokumentacja i repozytorium: https://github.com/Legrandin/pycryptodome 

