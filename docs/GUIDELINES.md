ZTKIK-projekt 

_ZTKIK, projekt, Praktyczne Projekty Badawczo-Programistyczne_ 

|**Nazwa przedmiotu:**|Zaawansowane Techniki Kryptografii i Kryptoanalizy|
|---|---|
|**Poziom i kierunek studiów:**|Studia II stopnia (magisterskie) | Kierunek: Informatyka | Specjalność:<br>Cyberbezpieczeństwo|
|**Forma zajęć:**|Projekt|
|**Forma realizacji projektów:**|Praca w zespołach 2–4 osobowych (Wybór 1 projektu z 12 propozycji)|
|**Wymagania sprzętowe:**|100% Wykonalność Programowa (PC/Laptop + Python/Colab + Internet,<br>BEZ fizycznego sprzętu)|



# **1.** 

## **Słownik Akademicki Skrótów i Pojęć (Acro-Dictionary)** 

|**Skrót / Pojęcie**||
|---|---|
|**AI / ML**|Artificial Intelligence / Machine Learning – Sztuczna inteligencja i uczenie<br>maszynowe.|
|**RNN / LSTM**|Recurrent Neural Network / Long Short-Term Memory – Rekurencyjne sieci<br>neuronowe dedykowane do przetwarzania sekwencji i ciągów znaków (np. haseł).|
|**RF / DT**|Random Forest / Decision Tree – Drzewa decyzyjne i lasy losowe do szybkiej i<br>czytelnej klasyfikacji cech.|
|**k-NN / SVM**|k-Nearest Neighbors / Support Vector Machine – Klasyczne algorytmy klasyfikacji i<br>analizy skupień.|
|**CNN**|Convolutional Neural Network – Konwolucyjne sieci neuronowe stosowane w<br>analizie obrazów i stegananalizie LSB.|
|**GA**|Genetic Algorithm – Algorytmy genetyczne służące do ewolucyjnego przeszukiwania<br>przestrzeni kluczy/podstawień.|
|**NLP / TF-IDF**|Natural Language Processing / Term Frequency-Inverse Document Frequency –<br>Przetwarzanie języka naturalnego i ekstrakcja cech tekstowych.|
|**HTTPS / TLS**|Hypertext Transfer Protocol Secure / Transport Layer Security – Szyfrowane<br>protokoły komunikacji sieciowej.|
|**LSB**|Least Significant Bit – Najmniej znaczący bit w pikselu obrazu, używany w<br>steganografii do ukrywania danych.|
|**PRNG / LCG**|Pseudorandom Number Generator / Linear Congruential Generator – Generatory<br>liczb pseudolosowych.|
|**PHE / Paillier**|Partially Homomorphic Encryption / Paillier Cryptosystem – Szyfrowanie częściowo<br>homomorficzne pozwalające na dodawanie zaszyfrowanych wartości.|
|**FL / FedAvg**|Federated Learning / Federated Averaging – Uczenie federacyjne pozwalające na<br>rozproszony trening bez dzielenia się danymi.|
|**AE / MSE**|Autoencoder / Mean Squared Error – Autoenkodery głębokie do bezsuperwizyjnej<br>detekcji anomalii (błąd rekonstrukcji MSE).|
|**COA / KPA**|Ciphertext-Only Attack / Known-Plaintext Attack – Model dostępu przeciwnika<br>(tylko szyfrogram / znany tekst jawny).|


# **2. Rygor Metodologiczny: Formalny Model Zagrożeń (Threat Model)** 

Każdy projekt realizowany przez zespół studencki musi definiować formalny Model Zagrożeń (Threat Model). Podejście to gwarantuje utrzymanie akademickiego rygoru naukowego, zmuszając studentów do precyzyjnego określenia granic bezpieczeństwa badanego systemu: 

- **Profil Przeciwnika (Adversary Profile):** Określenie czy przeciwnik jest bierny (Passive Eavesdropper – obserwujący pakiet lub szyfrogram) czy aktywny (Active Attacker – modyfikujący wektory cech lub wysyłający zapytania). 

- **Interfejs Dostępny dla Przeciwnika:** Zdefiniowanie poziomu dostępu – COA (tylko szyfrogram), KPA (sparowany tekst jawny i szyfrogram), dostęp do logów HTTPS czy próbek malware. 

- **Zasada Kerckhoffsa:** Założenie pełnej jawności stosowanych modeli ML, architektury sieci oraz kodu źródłowego. Bezpieczeństwo zależy wyłącznie od klucza lub tajności haseł. 

- **Ilorazowe Kryterium Sukcesu:** Sformułowanie jednoznacznego wskaźnika sukcesu ataku (np. Accuracy > 85%, F1-Score > 0.90, ROC-AUC > 0.92, MSE > 0.35). 

# **3. System Oceniania Projektów Zespołowych** 

W celu zapewnienia pełnej sprawiedliwości i ujednolicenia oceny końcowej, niezależnie od wybranego tematu projektu, stosuje się dwuosiowy system weryfikacji efektów uczenia się (70% ocena zespołowa, 30% ocena indywidualna): 

|**Kryterium Oceny**|**Waga**|**Opis Zakresu Weryfikacji**|
|---|---|---|
|**Poprawność Teoretyczna & Threat**<br>**Model**|**15%**|Poprawność zdefiniowania problemu kryptoanalitycznego i<br>profilu przeciwnika.|
|**Metodyka Badawcza & Grupa**<br>**Kontrolna**|**15%**|Prawidłowy dobór grupy kontrolnej, hiperparametrów i<br>podziału danych.|
|**Jakość Kodu Python & Git**|**15%**|Czytelność kodu, modularność, obecność pliku<br>requirements.txt oraz historia commitów w Git.|
|**Analiza Bezpieczeństwa & Próba**<br>**Ataku**|**12.5%**|Przeprowadzenie eksperymentalnej próby<br>przełamania/klasyfikacji i wyliczenie metryk.|
|**Raport Zespołowy (IEEE/ACM)**|**12.5%**|Struktura raportu naukowego z opisem eksperymentów,<br>wykresami i wnioskami.|
|**Indywidualna Obrona Zespołowa**|**15%**|Odpowiedzi na pytania problemowe podczas końcowej<br>prezentacji projektu.|
|**Indydidualna Macierz Wkładu**<br>**(Contribution Matrix)**|**15%**|Weryfikacja indywidualnego wkładu każdego członka<br>zespołu na podstawie logów Git.|


# **4. Wykaz Projektów Badawczo-Programistycznych** 

## **Projekt 2: Klasyfikacja Rodzin Szyfrów Blokowych na Podstawie Cech Statystycznych i Random Forest** 

_Nazwa angielska: Project 2: Cipher Family Classification Using Statistical Features and Random Forest_ **Słownik skrótów: RF (Random Forest), DT (Decision Tree), NIST SP 800-22.** 

|**Opis i Cel Badawczy:**|Wykorzystanie algorytmu Random Forest do automatycznego rozpoznawania z jakiego<br>szyfru (AES, DES, 3DES, RC4) pochodzi dany szyfrogram na podstawie cech<br>statystycznych przy zredukowanej liczbie rund.|
|---|---|
|**Formalny Threat Model:**|Ciphertext-Only Attack (COA). Przeciwnik posiada wyłącznie bloki szyfrogramów bez<br>znajomości klucza.|
|**Scenariusz / Kontekst:**|Automatyczna identyfikacja algorytmów w systemach do przechwytywania i analizy<br>ruchu sieciowego w centrach SOC.|
|**Etapy Realizacji (Phases):**|1. Wygenerowanie szyfrogramów w PyCryptodome; 2. Ekstrakcja cech statystycznych<br>(entropia, autokorelacja, monobit); 3. Trening Random Forest w Scikit-learn; 4. Ocena<br>macierzy pomyłek.|
|**Próba Ataku / Kryterium:**|Osiągnięcie trafności klasyfikacji Accuracy > 88% w odróżnianiu zredukowanego AES od<br>DES.|
|**Baza Danych & Link:**|Algorytmicznie generowane szyfrogramy – PyCryptodome:<br>https://github.com/Legrandin/pycryptodome|



### **Literatura Naukowa (IEEE/APA):** 

- Alani, M. M. (2012). Applications of Machine Learning in Cryptography: A Survey. arXiv:1206.5160. 

- Rukhin, A. et al. (2010). A Statistical Test Suite for Random and Pseudorandom Number Generators. NIST SP 800-22. 

- Breiman, L. (2001). Random Forests. Machine Learning, 45(1), 5-32. 

