# NovaOS 3.5.2 „New era of apps” 🚀🎮

Nowa era aplikacji + przygotowanie do instalacji na prawdziwym komputerze obok Windowsa.

![NovaOS](NovaOS-screenshot.png)

## Co nowego w 3.5.2
- 🎮 **Roblox** (przez Sober) i **Steam** w Nova Aplikacje – przy uruchomieniu NovaOS ostrzega, gdy brakuje sterowników NVIDIA (przycisk „Zainstaluj sterowniki”) albo gdy to maszyna wirtualna, w której gry nie ruszą
- 🖥️ **Monitory do 540 Hz** – NovaOS sam włącza najwyższe odświeżanie monitora (144/240/360/540 Hz); zmienisz je w Ustawienia systemu → Ekran
- ✅ **Naprawione zamykanie okien** – przycisk ✕ w oknach NovaOS (Powitanie, Nova Aplikacje, Naprawa, Nova Update) znowu działa, a okna nie lagują bez sterownika grafiki
- 🍃 Maszyna wirtualna bez akceleracji 3D → **Tryb lekki włącza się sam**
- 📁 **Polskie nazwy folderów**: Pulpit, Dokumenty, Pobrane, Muzyka, Obrazy, Wideo
- 🪐 **Logo NovaOS przy uruchamianiu** zamiast logo Ubuntu, polski pokaz slajdów w instalatorze
- 🧰 Dodatki do **VMware**, menu wyboru systemu tylko gdy jest Windows (na VirtualBoxie start od razu)

## Co nowego w 3.5
- 🚀 **Nova Aplikacje** – nowy sklep z aplikacjami: **Spotify, YouTube, Netflix, TikTok, Messenger, Claude** (+ WhatsApp, Discord, Chrome), każda jednym kliknięciem i z ikoną w menu Start
- ❄️🎃 **Efekty sezonowe** – śnieg na pulpicie w grudniu, liście, nietoperze i dynie w październiku; włączają się same według daty, da się je wyłączyć
- ✨ **Animacje okien** – efekt „magicznej lampy” przy minimalizowaniu, płynne otwieranie, zamykanie i maksymalizowanie
- 🍃 **Tryb lekki** – jeden przełącznik w szybkich ustawieniach wyłącza efekty i animacje na słabszym komputerze
- ⚡ **Szybkie ustawienia** – nowe kafelki: Tryb lekki, Efekty sezonowe, Aplikacje
- 🖥️ **Wybór systemu przy starcie** – po instalacji obok Windowsa menu NovaOS / Windows przez 10 s, z nowym motywem NovaOS
- 🛡️ **Bezpieczniejszy instalator** – nie zaznacza już sam „Wyczyść dysk”, więc nie skasujesz Windowsa przez przypadek
- 🟩 **Sterowniki NVIDIA** – NovaOS sam wykryje kartę NVIDIA i zaproponuje instalację jednym kliknięciem (też w Naprawa → Sterowniki NVIDIA)

![Wybór systemu](wybor-systemu.png)

## Masz NovaOS 3.0 albo 3.5? Zaktualizuj bez reinstalacji
Otwórz **Nova Update** → *Pobierz i zainstaluj*, potem wyloguj się i zaloguj ponownie. Gotowe ✅

## Jak pobrać (nowa instalacja)
1. Pobierz ZIP: https://github.com/Xd629/NovaOS/archive/refs/heads/novaos.zip
2. Wypakuj, wejdź do folderu `iso`, kliknij dwa razy `join.bat`
3. Powstanie `NovaOS-3.5.2-amd64.iso`: daj go do VirtualBoxa/VMware (Ubuntu 64-bit, 4+ GB RAM, 2+ CPU, dysk 30 GB)

## Instalacja na prawdziwym komputerze obok Windowsa
1. Zrób kopię ważnych plików 💾
2. Nagraj ISO na pendrive (min. 8 GB) programem **Rufus** – jak zapyta, wybierz tryb **DD**
3. W Windowsie: Zarządzanie dyskami → zmniejsz partycję C: o min. 60 GB
4. W BIOS-ie (Gigabyte: klawisz **Del**) wyłącz **Secure Boot**, uruchom z pendrive'a (**F12**)
5. W instalatorze wybierz **„Zainstaluj obok”** albo **„Ręczne partycjonowanie”** – **nie** „Wyczyść dysk”!
6. Po restarcie zobaczysz menu: **NovaOS / Windows** 🎉
7. Masz kartę NVIDIA? Kliknij „Zainstaluj” w powiadomieniu o sterownikach i zrestartuj

## Masz NovaOS 2.0?
Otwórz terminal (Ctrl+Alt+T) i wpisz:
```
wget -qO- https://raw.githubusercontent.com/Xd629/NovaOS/updates/install.sh | sudo bash
```
Potem wyloguj się i zaloguj ponownie. Kolejne wersje przychodzą same przez **Nova Update**.

## Logo NovaOS przy starcie VirtualBoxa
Wyłącz maszynę, wejdź do folderu `bios`, kliknij dwa razy `ustaw-logo.bat` i wpisz nazwę maszyny.
