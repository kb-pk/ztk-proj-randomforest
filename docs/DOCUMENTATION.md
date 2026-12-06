# Projekt 2: Klasyfikacja rodzin szyfrów blokowych na podstawie cech statystycznych i Random Forest 


## **Plan Prac (DO USUNIĘCIA)** 

|**Co?**|**Kto?**|**Zrobione**|
|---|---|---|
|Szablon sprawozdania|MG|TAK|
|Kickstart projektu i repo|MG, KB||
|Rozdziały wstępne 1, 2, 3|||
|Generowanie szyfrogramów (i rozdział 4)|KB||
|Ekstrakcja cech statystycznych (i rozdział 5)|MG||
|Metoda klasyfikacji szyfrów (i rozdział 6)|MG||
|Eksperymenty i wyniki (rozdział 7)|||
|Podsumowanie + streszczenie|||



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

Rozdział opisuje, jakie liczby (cechy) wyliczamy z każdego szyfrogramu i jak działa moduł, który je liczy. 

### **5.1. Lista cech** 

Trzy pierwsze cechy wymienia opis projektu. Pozostałe są propozycją – można je dodać lub pominąć. 

|Cecha|Co mierzy|Źródło|
|---|---|---|
|Entropia Shannona|Jak równo rozkładają się wartości bajtów|wymagania|
|Autokorelacja|Podobieństwo ciągu do jego przesuniętej kopii|wymagania|
|Test monobitowy|Czy zer i jedynek jest mniej więcej tyle samo|wymagania, NIST SP<br>800-22|
|Test chi-kwadrat bajtów|Czy wszystkie 256 wartości bajtu pojawia się równie<br>często|propozycja|
|Test serii (runs)|Liczba ciągów takich samych bitów z rzędu|propozycja, NIST SP<br>800-22|
|Powtórzenia bloków 8 i<br>16 bajtów|Czy te same bloki się powtarzają (zdradza rozmiar<br>bloku)|propozycja|



- Przy każdej cesze: krótki opis słowny i wzór. Przykład dla entropii (p_i to częstość bajtu o wartości i): 

H = -\sum_{i=0}^{255} p_i \log_2 p_iH = -\sum_{i=0}^{255} p_i \log_2 p_i

- Przykład dla testu monobitowego (x_i to kolejne bity, n to liczba bitów): 

S = \frac{\left| \sum_{i=1}^{n} (2x_i - 1) \right|}{\sqrt{n}}S = \frac{\left| \sum_{i=1}^{n} (2x_i - 1) \right|}{\sqrt{n}} 

### **5.2. Moduł ekstrakcji cech** 

- Wejście: szyfrogram (bajty). Wyjście: wektor cech (jeden wiersz tabeli). 

- Wynik zapisywany do pliku CSV: jeden wiersz = jedna próbka, ostatnie kolumny = nazwa szyfru i liczba rund. Liczba rund służy tylko do wyboru danych w eksperymentach – nie jest cechą dla modelu. 

- Jakie biblioteki są użyte (np. NumPy) i ile trwa liczenie cech. 

### **5.3. Wstępna analiza cech** 

- Wykres rozkładu każdej cechy dla każdego szyfru (np. wykres pudełkowy). 

- Krótki komentarz: które cechy już na oko różnią szyfry, a które nie. 

## **6. Implementacja metody klasyfikacji** 

Rozdział opisuje moduł rozpoznawania algorytmu: przygotowanie danych, trening modelu i użycie go na nowych szyfrogramach. 

### **6.1. Przygotowanie danych (preprocessing)** 

- Wczytanie pliku CSV z cechami, zamiana nazw szyfrów na liczby (etykiety). 

- Sprawdzenie braków i błędnych wartości. 

- Podział na zbiór treningowy i testowy (np. 80/20), z zachowaniem proporcji klas i stałym seedem. 

- Uwaga: Random Forest nie wymaga skalowania cech – warto to krótko napisać. 

### **6.2. Model Random Forest** 

- Użyta klasa: RandomForestClassifier z biblioteki scikit-learn. 

- Tabela hiperparametrów, np.: 

|Hiperparametr|Co oznacza|Sprawdzane wartości|Wybrana wartość|
|---|---|---|---|
|n_estimators|liczba drzew|[DO UZUPEŁNIENIA]|[DO UZUPEŁNIENIA]|
|max_depth|maksymalna głębokość<br>drzewa|[DO UZUPEŁNIENIA]|[DO UZUPEŁNIENIA]|
|min_samples_leaf|min. liczba próbek w<br>liściu|[DO UZUPEŁNIENIA]|[DO UZUPEŁNIENIA]|
|random_state|seed|–|[DO UZUPEŁNIENIA]|



- Jak dobrano hiperparametry: np. GridSearchCV z walidacją krzyżową (5 części) tylko na zbiorze treningowym. 

### **6.3. Klasyfikacja nowego szyfrogramu** 

- Zapis wytrenowanego modelu do pliku (np. joblib). 

- Funkcja, która dla jednego szyfrogramu liczy cechy i zwraca nazwę szyfru. 

### **6.4. Opis kodu** 

- Krótki opis plików w repozytorium i bibliotek z requirements.txt. 

- Jak uruchomić cały proces – w skrócie, szczegóły w README.md. 

## **7. Eksperymenty i wyniki** 

Rozdział opisuje moduł testów: jakie eksperymenty zrobiono, jak liczono metryki i jakie wyszły wyniki. 

### **7.1. Środowisko** 

- Sprzęt / Google Colab, wersja Pythona i bibliotek (z requirements.txt), użyty seed. 

### **7.2. Plan eksperymentów** 

|Nr|Co sprawdzamy|Klasy|Ustawienia|
|---|---|---|---|
|E1|Kryterium główne|AES (mniej rund) vs DES|liczba rund AES: [DO UZUPEŁNIENIA],<br>DES pełny|
|E2|Rozpoznanie wszystkich<br>szyfrów|AES, DES, 3DES, RC4|Losowa liczba rund zarówno podczas<br>treningu jak i zgadywania|
|E3|Grupa kontrolna|pełny AES vs losowe<br>bajty, model losowy|pełna liczba rund|
|E4|Wpływ liczby rund na<br>dokładność|AES, DES, 3DES, RC4|liczba rund jednego szyfru od 1 do<br>pełnej, pozostałe pełne; dla każdej<br>wartości osobny trening i test|



### **7.3. Metryki** 

- Accuracy – jaka część próbek została dobrze rozpoznana: 

Accuracy = \frac{\text{liczba poprawnych odpowiedzi}}{\text{liczba wszystkich próbek}}Accuracy = \frac{\text{liczba poprawnych odpowiedzi}}{\text{liczba wszystkich próbek}} 

- Precision, Recall i F1 dla każdej klasy – krótka definicja jednym zdaniem. 

- Macierz pomyłek – tabela: które szyfry model myli z którymi. 

### **7.4. Grupa kontrolna** 

Wymagana w ocenie projektu. Służy do porównania: czy model faktycznie coś rozpoznaje, czy zgaduje. Określenie, że przy accuracy > 50% model jest lepszy niż losowe zgadywanie. W realnych przypadkach wykorzystywane liczby rund są różne, więc E2 sprawdza ten przypadek. 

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

