# Selenium + Pytest Demo Framework – Saucedemo

Automatyzacja testów demo sklepu [Sauce Demo](https://www.saucedemo.com/) przy użyciu Selenium i Pytest.  
Projekt pokazuje podstawowe scenariusze testowe dla logowania, dodawania produktów do koszyka oraz walidacji błędnych danych logowania.



## 🔹 Technologie

- Python 3.14  
- Selenium WebDriver  
- Pytest  
- Pytest-HTML (raporty w formacie HTML)  
- WebDriver Manager (automatyczne pobieranie ChromeDriver)  


## 🔹 Jak uruchomić testy

1. Sklonuj repozytorium:  
git clone https://github.com/IgorP123321/selenium-saucedemo.git
cd selenium-saucedemo

Stwórz i aktywuj środowisko wirtualne:

python -m venv venv
# Windows
venv\Scripts\activate
# Linux / Mac
source venv/bin/activate

Zainstaluj zależności:

pip install -r requirements.txt

Uruchom testy i wygeneruj raport HTML:

pytest --html=raport.html --self-contained-html

Otwórz raport w przeglądarce:

start raport.html  # Windows
open raport.html   # Mac


🔹 Co testuje framework

Poprawne logowanie wszystkich standardowych użytkowników.

Negatywne logowanie: różne nieprawidłowe dane + komunikaty błędów.

Dodawanie produktów do koszyka i sprawdzanie widoczności przycisku „Remove”.

Raporty HTML z wynikami wszystkich testów.



🔹 Możliwe rozszerzenia

Checkout page – wypełnianie danych do zakupu (imię, nazwisko, kod pocztowy)

Testy dla wielu produktów w koszyku

Screenshots przy nieudanych testach

Testy end-to-end w pełnym scenariuszu zakupowym



🔹 Screenshot raportu



<img width="1915" height="753" alt="aeb85e97-239c-42e9-bcec-739ab42a1ee1" src="https://github.com/user-attachments/assets/0865312e-6990-423a-bec0-4c160914f8a1" />
