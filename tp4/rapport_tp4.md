# TP4 – Tests de performance et sécurité

## 1. Résultats K6

### Test Simple
- **Configuration** : 5 VUs, 10 secondes
- **Latence moyenne** : ~1.0 s  
- **P95** : ~1.1 s  
- **RPS moyen** : ~5 req/s  
- **Erreurs** : 0 %

### Test Ramping
- **Configuration** : montée progressive 0 → 200 VUs  
- **Durée totale** : 40s sur 3 étapes 
- **Latence HTTP moyenne** : 85.31 ms  
- **P95** : 139.28 ms  
- **RPS moyen** : 130.88 req/s  
- **Erreurs** : 0 %

---

## 2. Comparaison Test Simple vs Ramping

| Critère               | Test Simple           | Test Ramping                |
|-----------------------|-----------------------|-----------------------------|
| Nombre d’utilisateurs | 5 VUs                 | 0 → 200 VUs                 |
| Latence               | ~1 s                  | 85 ms                       |
| RPS moyen             | 5 req/s               | 130 req/s                   |
| Erreurs               | 0 %                   | 0 %                         |

**Conclusion** : Le test ramping permet d’observer la montée en charge du serveur, alors que le test simple sert à vérifier le fonctionnement basique de l’API.

---

## 3.1 . Résultats ZAP - HTTPS

- **Total URLs scannées** : 94  
- **PASS** : 48  
- **WARN-NEW** : 19  
- **FAIL-NEW** : 0  

### Vulnérabilités principales détectées
- Pas de headers de sécurité : `Strict-Transport-Security`, `X-Content-Type-Options`, `Permissions-Policy`, `CSP`  
- Contenu mixte sur certaines pages  
- Révélation d’info sensibles (SQL, commentaires dans le code source)  
- Absence de jetons anti-CSRF sur certaines pages  


### 🗂️ Tableau de criticité et priorisation

| Vulnérabilité | Niveau de risque | Impact potentiel | Charge de correction estimée | Priorité |
|----------------|------------------|------------------|------------------------------|-----------|
| Manque de `Content-Security-Policy` | Élevé | Injection de scripts (XSS) | Moyenne | Haute |
| Absence de `X-Frame-Options` | Moyen | Clickjacking | Faible | Moyenne |
| En-tête `Server` exposé | Faible | Fuite d’informations mineure | Très faible | Basse |


### Analyse
- Pas de fail critiques/High (FAIL-NEW = 0), mais plusieurs avertissements à corriger pour renforcer la sécurité (Medium/Low).  
![alt text](rapportHTTP.png)

---

## 3.2 . Résultats ZAP - HTTPS + HTTP

- **Total d’alertes détectées** : 30  
- **High** : 3  
- **Medium** : 9  
- **Low** : 11  
- **Informational** : 7  
- **False Positives** : 0  

### Vulnérabilités principales détectées
- **Injection de code** :  
  - `Cross Site Scripting (DOM Based)`  
  - `Cross Site Scripting (Reflected)`  
  - `SQL Injection`
- **Absence de protections applicatives** :  
  - Pas de `Anti-CSRF Tokens`  
  - Absence de `Content-Security-Policy (CSP)`  
  - `Missing Anti-clickjacking Header`
- **Problèmes de configuration** :  
  - `Insecure HTTP Method - PUT`  
  - `Secure Pages Include Mixed Content`  
  - `Server Leaks Version Information`  
- **Manque d’en-têtes de sécurité** :  
  - `Strict-Transport-Security`, `X-Content-Type-Options`, `Permissions-Policy`  
  - `X-Frame-Options` manquant sur certaines pages

---

### 🗂️ Tableau de criticité et priorisation

| Vulnérabilité                                | Niveau de risque | Impact potentiel                                | Charge de correction estimée | Priorité   |
|----------------------------------------------|------------------|-------------------------------------------------|------------------------------|------------|
| Cross Site Scripting (DOM Based / Reflected) | Élevé            | Injection de scripts malveillants côté client   | Moyenne                      | Très haute |
| SQL Injection                                | Élevé            | Compromission potentielle de la base de données | Moyenne à forte              | Très haute |
| Absence de `Content-Security-Policy`         | Moyen            | Injection indirecte / détournement de scripts   | Moyenne                      | Haute      |
| `Insecure HTTP Method - PUT`                 | Moyen            | Risque de modification non autorisée du contenu | Moyenne                      | Haute      |
| Manque d’en-têtes (`HSTS`, `X-Content-Type-Options`, `Permissions-Policy`) | Moyen | Vulnérabilité accrue face à certaines attaques navigateur | Faible | Moyenne |
| Fuite d’informations via en-tête `Server`    | Faible           | Informations sur la version du serveur          | Très faible                  | Basse      |
| Contenu mixte (HTTP/HTTPS)                   | Faible           | Risque d’injection via ressources non sécurisées| Moyenne                      | Moyenne    |

---

### Analyse
- **3 vulnérabilités critiques (High)** : XSS et SQL Injection, à corriger en priorité.  
- **9 vulnérabilités Medium** : principalement liées aux en-têtes de sécurité et à la configuration du serveur.  
- **11 vulnérabilités Low** : éléments informatifs ou mineurs à surveiller.  
- Les pages HTTP présentent davantage de risques liés au **manque de chiffrement** et à la **fuite potentielle d’informations sensibles**.  
- Prioriser la sécurisation du transport (forçage HTTPS) et la mise en place des politiques de sécurité manquantes.

![alt text](alertes.png)

---

## 4. Recommandations

### Performance
- Tester sur plusieurs navigateurs ou endpoints si nécessaire.  
- Mettre en place une surveillance continue des temps de réponse.  
- Optimiser les points critiques identifiés lors du ramping.   

### Sécurité
- Ajouter les headers de sécurité manquants : `Strict-Transport-Security`, `X-Content-Type-Options`, `CSP`.  
- Ajouter des jetons anti-CSRF sur les formulaires sensibles.  
- Enelever les informations sensibles dans le code (SQL, commentaires).  

### Rapport 
- Voir rapport complet ZAP `tp4/rapport_fullscan.html` et K6 `tp4/rapport.json`.

---