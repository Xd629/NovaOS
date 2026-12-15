# Plany na następną wersję NovaOS

Zrobić dopiero przy następnej aktualizacji (nowe ISO + paczka w Nova Update), nie wcześniej.

- [x] **Animacje okien** – płynne otwieranie/zamykanie, efekt „magicznej lampy” przy minimalizowaniu (pomysł 10)
- [x] **Motywy sezonowe** – śnieg na pulpicie w grudniu 🎄, dynie w październiku 🎃, włączane automatycznie wg daty, z opcją wyłączenia (pomysł 11)
- [x] **Tryb „Lekki”** – jeden przełącznik, który wyłącza efekty/animacje/przezroczystość na słabszym komputerze (pomysł 16)

Wszystko ma być ładne i działać też przez Nova Update (bez reinstalacji).

## Wersja 3.5 „New era of apps” (zamówione)
- [x] Apki: Spotify, YouTube, Netflix, TikTok, Messenger, Claude (jednym kliknięciem, ładne ikony, w Starcie i kreatorze)
- [x] Dual-boot z Windowsem: w instalatorze włączyć os-prober (`GRUB_DISABLE_OS_PROBER=false`), menu startowe widoczne 10 s z wyborem NovaOS / Windows, ładny motyw GRUB NovaOS
- [x] Sterownik NVIDIA (użytkownik ma RTX 4080 Super) – automatycznie przy instalacji na prawdziwym kompie, nie w VirtualBoxie
- [x] Przetestować pełną instalację na dysk obok Windowsa (Calamares)

## Wersja 3.5.2 (zamówione – Roblox, Steam, 540 Hz)
- [ ] **Roblox** (przez Sober) – przy pierwszym uruchomieniu ostrzeżenie: potrzebne sterowniki NVIDIA (przycisk „Zainstaluj sterowniki”) i że w VirtualBoxie nie zadziała
- [ ] **Steam** – jednym kliknięciem, to samo ostrzeżenie o sterownikach NVIDIA / VirtualBoxie
- [ ] **Monitory do 540 Hz** – automatycznie najwyższe odświeżanie monitora (144/240/360/540 Hz), wybór w ustawieniach
- [ ] Dodatki do VMware (open-vm-tools): auto-rozdzielczość, schowek
- [ ] Poprawki z testów 3.5: w trybie lekkim panel szybkich ustawień mniej przezroczysty (czytelność), minimalna szerokość okna Nova Aplikacje, polskie napisy w pokazie slajdów instalatora, polskie nazwy folderów (Pulpit, Dokumenty…), logo NovaOS zamiast Ubuntu przy uruchamianiu

## Wersja 3.5.1 (zrobione)
- [x] Menu wyboru systemu tylko gdy jest Windows/inny system (na VirtualBoxie start od razu)
