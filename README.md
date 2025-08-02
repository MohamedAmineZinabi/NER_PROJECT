
Ce projet utilise **spaCy** pour détecter automatiquement les entités nommées (personnes, lieux, organisations, dates, etc.) dans un texte, avec une interface simple via **Streamlit**.

---

## 📌 Fonctionnalités

- 📥 Entrée d’un texte libre
- 🔍 Détection des entités avec le modèle **fr_core_news_lg**
- 🧠 Affichage des entités reconnues et leurs types
- 🌐 Interface Web minimaliste avec Streamlit

---

## 🖼️ Aperçu

![Capture d'écran](img.png)

---

## ⚙️ Installation

### 1. Cloner le dépôt

```bash
git clone https://github.com/ton-utilisateur/ner-app.git
cd ner-app
```

### 2. Installer les dépendances Python

```bash
pip install -r requirements.txt
```

### 3. Télécharger le modèle spaCy

```bash
python -m spacy download fr_core_news_lg
```

### 4. Lancer l'application

```bash
streamlit run app.py
```

---

## 📝 Exemple de texte à tester

```text
Emmanuel Macron, président de la République française, a rencontré Angela Merkel à Berlin le 14 juillet 2021 pour discuter de la politique économique européenne. Microsoft prévoit d’ouvrir un centre de recherche à Paris.
```

---

## 📦 Fichiers du projet

```
ner_app/
├── app.py               # Interface Streamlit
├── ner.py               # Logique de traitement NLP avec spaCy
├── requirements.txt     # Dépendances Python
├── README.md            # Ce fichier
```

---

## 🔧 Dépendances principales

- [spaCy](https://spacy.io/)
- [Streamlit](https://streamlit.io/)

---

## 💡 À propos du modèle utilisé

Ce projet utilise le modèle **`fr_core_news_lg`**, qui contient :
- Un corpus large (≈ 379 Mo)
- Des vecteurs de mots FastText
- Une meilleure précision pour la NER en français

---

## 🙋‍♂️ Auteur

> Mohamed Amine ZINABI  
> [zinabiamine1234@gmail.com](mailto:zinabiamine1234@gmail.com)

---

