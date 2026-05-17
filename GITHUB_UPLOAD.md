# Caricare su GitHub

## 1. Repository nuovo

Su GitHub: **New repository** → nome es. `EffyAssistant` → **non** aggiungere README (c’è già qui).

## 2. Primo push (PowerShell)

```powershell
cd C:\Users\MennE\Desktop\EffyAssistant
git init
git add .
git status
git commit -m "EffyAssistant: client ClassicUO, ClassicAssist e GUI Python"
git branch -M main
git remote add origin https://github.com/TUO_UTENTE/EffyAssistant.git
git push -u origin main
```

## 3. Cosa non finisce su GitHub (`.gitignore`)

- `ClassicUO/settings.json` (account e password)
- Profili di gioco e log

## 4. Dopo il clone (altro PC)

1. `copy ClassicUO\settings.example.json ClassicUO\settings.json` e compila i campi.
2. `Configura-Plugin.bat` → spunta ClassicAssist → Salva.
3. `Avvia-ClassicUO.bat` / `python gui.py`

## 5. File grandi

Se il push fallisce per dimensione (~100 MB per file), installa Git LFS:

```powershell
git lfs install
git lfs track "ClassicUO/cuo.dll"
git lfs track "ClassicUO/SDL3.dll"
git add .gitattributes
git add .
git commit -m "Track large binaries with LFS"
git push
```

## 6. Aggiornare ClassicUO dalla build locale

Dopo `build-naot.ps1` in ClassicUO-main:

```powershell
powershell -File .\scripts\package-github.ps1
git add ClassicUO
git commit -m "Aggiorna bundle ClassicUO"
git push
```
