# Deployment Guide for ExCheck MVP

## ✅ Allerede gjort:
- ✅ Git repository initialisert
- ✅ Alle filer commitet lokalt
- ✅ requirements.txt opprettet
- ✅ vercel.json opprettet

## Neste steg:

### 1. Opprett GitHub Repository

1. Gå til: https://github.com/new
2. Repository navn: `excheck-mvp`
3. **IKKE** hukk av for README, .gitignore eller lisens (vi har dette allerede)
4. Klikk "Create repository"

### 2. Koble til GitHub (Kjør disse kommandoene)

```bash
cd "C:\Users\remi_\Hac Tool\excheck-mvp"
git remote add origin https://github.com/DITT_BRUKERNAVN/excheck-mvp.git
git branch -M main
git push -u origin main
```

**Viktig:** Erstatt `DITT_BRUKERNAVN` med ditt faktiske GitHub-brukernavn!

### 3. Deploy til Vercel

1. Gå til: https://vercel.com
2. Klikk "Sign Up" og logg inn med GitHub
3. Klikk "New Project"
4. Velg `excheck-mvp` repository
5. Vercel vil automatisk oppdage Python-prosjektet
6. Klikk "Deploy"

Vercel vil automatisk:
- Installere dependencies fra requirements.txt
- Deploye FastAPI-applikasjonen
- Gi deg en URL til den live applikasjonen

## Alternativ: Hvis du vil gjøre alt via terminal

Du kan installere GitHub CLI først:
```bash
winget install --id GitHub.cli
```

Deretter:
```bash
gh auth login
gh repo create excheck-mvp --public --source=. --remote=origin --push
```

Etter det, gå til Vercel og importer prosjektet fra GitHub.

