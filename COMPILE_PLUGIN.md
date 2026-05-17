# Come Compilare il Plugin C# 🔧

Guida per compilare **EffyAssistantBridge.cs** in un DLL di ClassicUO.

---

## 📋 Requisiti

- **Visual Studio 2019+** o **Visual Studio Community** (free)
- **.NET Framework 4.8+**
- **ClassicUO installato**
- EffyAssistantBridge.cs

---

## 🚀 Metodo 1: Compilazione Manuale (Consigliato)

### Step 1: Installa Visual Studio (se non lo hai)

1. Scarica: https://visualstudio.microsoft.com/downloads/
2. Seleziona: "Visual Studio Community" (FREE!)
3. Durante l'installazione, seleziona:
   - ✅ Desktop .NET development
   - ✅ .NET Framework 4.8

### Step 2: Crea Nuovo Progetto

1. **File → New → Project**
2. Seleziona: **Class Library (.NET Framework)**
3. Framework: **.NET Framework 4.8**
4. Nome: **EffyAssistantBridge**
5. Clicca: **Create**

### Step 3: Aggiungi il File

1. In Solution Explorer, cancella **Class1.cs**
2. Clicca con tasto destro: **Add → Existing Item**
3. Seleziona: **EffyAssistantBridge.cs**
4. Clicca: **Add**

### Step 4: Compila

1. **Build → Build Solution**
2. Attendi completamento
3. Controlla l'output: "Build succeeded"

### Step 5: Trova il DLL

Il file compilato si trova in:

```
[ProjectFolder]\bin\Debug\EffyAssistantBridge.dll
```

Oppure (Release):

```
[ProjectFolder]\bin\Release\EffyAssistantBridge.dll
```

---

## 🎯 Metodo 2: Compilazione da Prompt

### Usa csc.exe (Compiler C# built-in)

```bash
# Trova il compilatore
C:\Program Files\Microsoft Visual Studio\2022\Community\MSBuild\Current\Bin\Roslyn\csc.exe

# Compila
csc.exe /target:library /out:EffyAssistantBridge.dll EffyAssistantBridge.cs
```

Output: `EffyAssistantBridge.dll` nella cartella corrente

---

## 📦 Installa il Plugin in ClassicUO

### Step 1: Copia il DLL

Copia il file compilato `.dll`:

```
Da:  C:\[Percorso]\EffyAssistantBridge.dll
A:   C:\Users\[YourUser]\AppData\Local\ClassicUO\Plugins\
```

### Step 2: Verifica Cartella Plugins

Assicurati che la cartella esista:

```
C:\Users\[YourUser]\AppData\Local\ClassicUO\Plugins\
```

Se non esiste, creala manualmente.

### Step 3: Abilita in ClassicUO

1. Apri **ClassicUO**
2. Vai a: **Settings → Plugins**
3. Cerca: **EffyAssistantBridge**
4. Clicca: **Enable**
5. Riavvia: **ClassicUO**

### Step 4: Verifica Attivazione

Controlla la console di ClassicUO per:

```
[EffyAssistant] Bridge initialized on port 5555
```

---

## ✅ Testa la Connessione

```bash
cd C:\Users\MennE\Desktop\EffyAssistant
python uo_client.py
```

Dovresti vedere:

```
✓ Connected to ClassicUO plugin!
```

---

## 🐛 Troubleshooting

### Errore: "Cannot find mscorlib"

**Soluzione:**
- Assicurati di usare .NET Framework 4.8
- Nel progetto: Properties → Target Framework → .NET Framework 4.8

### Errore: "Access Denied"

**Soluzione:**
- Chiudi ClassicUO prima di copiare il DLL
- Riavvia ClassicUO dopo aver copiato

### Errore: "Plugin not found"

**Soluzione:**
- Verifica il percorso: `AppData\Local\ClassicUO\Plugins\`
- Assicurati che il file sia `.dll` (non `.exe`)
- Riavvia ClassicUO

### Errore: "Bridge not responding"

**Soluzione:**
- Verifica che il plugin sia abilitato in Settings
- Controlla che tu sia in-game (non login screen)
- Controlla firewall su porta 5555

---

## 📝 File Generato

Dopo la compilazione avrai:

```
EffyAssistantBridge.dll     ← Questo serve!
  ↓
Copia in → C:\Users\[User]\AppData\Local\ClassicUO\Plugins\
  ↓
Abilita in ClassicUO Settings
  ↓
Connetti con Python!
```

---

## 🎯 Quick Compile (30 secondi)

```bash
# 1. Apri Visual Studio
# 2. File → Open → Project
# 3. Seleziona cartella ClassicUO_Plugin
# 4. Build → Build Solution
# 5. Copia .dll da bin\Debug\ a Plugins\
# 6. Abilita in ClassicUO
# 7. Restart ClassicUO
# 8. Test: python uo_client.py
```

---

## 🔧 Personalizzazione

Se vuoi modificare il plugin:

1. Apri EffyAssistantBridge.cs in Visual Studio
2. Modifica il codice
3. Build → Build Solution
4. Copia nuovo DLL in Plugins/
5. Riavvia ClassicUO

---

## 📚 Risorse

- **ClassicUO GitHub**: https://github.com/andreakarasho/ClassicUO
- **Visual Studio Community**: https://visualstudio.microsoft.com/
- **.NET Framework 4.8**: https://dotnet.microsoft.com/

---

**Fatto!** Ora hai il plugin compilato e installato! 🎉

Prossimo step: Testa la connessione con `python uo_client.py`
