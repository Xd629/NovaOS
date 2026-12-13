# NovaOS 3.0 🪐

Całkiem nowy, ładny wygląd + aktualizacje bez reinstalacji (jak Windows Update).

![NovaOS 3.0](NovaOS-screenshot.png)

## Co nowego
- 🎨 Nowe ikony, kursor NovaOS, zaokrąglone okna, 4 tapety, jasny i ciemny motyw, 8 kolorów akcentu
- 🪟 Menu Start w stylu Windows 11, wyszukiwanie pod klawiszem Windows, pasek zadań na środku
- ⚡ Szybkie ustawienia (Win+A): internet, tryb ciemny, światło nocne, głośność, mikrofon
- 🔐 Nowy ekran logowania z zegarem i pogodą
- 👋 Kreator „pierwszych kroków” (wygląd, kolor, tapeta, aplikacje)
- 🔊 Dźwięki startu i wyłączania
- 🛠️ „Napraw internet” i „Napraw dźwięk i mikrofon” jednym kliknięciem
- 🧲 Przyciąganie okon do krawędzi i skróty jak w Windows (Win+E, Win+D, Win+strzałki, Ctrl+Shift+Esc, Win+Shift+S…)
- 💬 WhatsApp (obok Chrome i Discorda)
- 🔄 **Nova Update**: aktualizacje bez reinstalacji + przywracanie starszej wersji (od 3.0 w górę)
- 🖥️ Logo NovaOS na ekranie startowym VirtualBoxa (folder `bios`)

## Jak pobrać (nowa instalacja)
1. Pobierz ZIP: https://github.com/Xd629/NovaOS/archive/refs/heads/novaos.zip
2. Wypakuj, wejdź do folderu `iso`, kliknij dwa razy `join.bat`
3. Powstanie `NovaOS-3.0-amd64.iso`: daj go do VirtualBoxa (Ubuntu 64-bit, 4 GB RAM, 2+ CPU, dysk 30 GB)

## Masz NovaOS 2.0? Zaktualizuj bez reinstalacji
Otwórz terminal (Ctrl+Alt+T) i wpisz:
```
wget -qO- https://raw.githubusercontent.com/Xd629/NovaOS/updates/install.sh | sudo bash
```
Potem wyloguj się i zaloguj ponownie. Od 3.0 kolejne wersje przychodzą same przez **Nova Update**.

## Logo NovaOS przy starcie VirtualBoxa
Wyłącz maszynę, wejdź do folderu `bios`, kliknij dwa razy `ustaw-logo.bat` i wpisz nazwę maszyny.
