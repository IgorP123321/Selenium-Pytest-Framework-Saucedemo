# Selenium + Pytest Demo Framework – Saucedemo

Automatyzacja testów demo sklepu [Sauce Demo](https://www.saucedemo.com/) przy użyciu Selenium i Pytest.  
Projekt pokazuje podstawowe scenariusze testowe dla logowania, dodawania produktów do koszyka oraz walidacji błędnych danych logowania.

---

## 🔹 Technologie

- Python 3.14  
- Selenium WebDriver  
- Pytest  
- Pytest-HTML (raporty w formacie HTML)  
- WebDriver Manager (automatyczne pobieranie ChromeDriver)  

## 🔹 Struktura projektu

selenium-saucedemo/
│
├─ tests/ # wszystkie testy
│ ├─ test_login.py # testy logowania poprawnego
│ ├─ test_login_negative.py # testy negatywne logowania
│ ├─ test_cart.py # testy dodawania/usuwania produktów
│
├─ pages/ # Page Object Model
│ ├─ base_page.py # podstawowa klasa z metodami click/type
│ ├─ login_page.py # strona logowania
│ ├─ inventory_page.py # strona produktów / koszyk
│
├─ conftest.py # fixture drivera i logowania
├─ requirements.txt # wymagane paczki
├─ README.md
├─ pytest.ini # (opcjonalnie) konfiguracja markerów
└─ .gitignore


---

## 🔹 Jak uruchomić testy

1. Sklonuj repozytorium:  
```bash
git clone https://github.com/TWOJE_KONTO/selenium-saucedemo.git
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
![alt text](image.png)