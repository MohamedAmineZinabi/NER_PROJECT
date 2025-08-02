import streamlit as st
from ner import extract_entities

st.title("🔍 Reconnaissance d'Entités Nommées (NER)")

text_input = st.text_area("Entrez le texte", height=300)

if st.button("Extraire les entités"):
    if text_input.strip():
        entities = extract_entities(text_input)
        st.write("### Entités détectées :")
        if entities:
            for ent, label in entities:
                st.markdown(f"- **{ent}** : _{label}_")
        else:
            st.info("Aucune entité trouvée.")
    else:
        st.warning("Veuillez insérer un texte.")