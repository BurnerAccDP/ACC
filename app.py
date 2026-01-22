import streamlit as st

st.set_page_config(page_title="Destino Acadêmico", page_icon="🎓")

st.header("Descubra sua Faculdade")

o = st.selectbox("Você aceitaria fazer faculdade em outra cidade?", ["Selecione", "Sim", "Não"])
tentou_unicamp = st.selectbox("Você tentou curso concorrido (Med/Dir/Eng) na UNICAMP?", ["Selecione", "Sim", "Não"])
cor = st.text_input("Qual é a sua cor/raça?").lower().strip()

nao_lista = ['nao', 'não', 'n']
sim_lista = ['sim', 's']
branco_lista = ['branco', 'branca', 'branquissim']

if st.button("Ver Resultado"):
    if o != "Selecione" and tentou_unicamp != "Selecione" and cor != "":
        c1 = o.lower() in nao_lista
        c2 = tentou_unicamp.lower() in sim_lista
        c3 = any(x in cor for x in branco_lista)

        if c1 and c2 and c3:
            st.success("### Seu destino é a PUC-Campinas! 🦅")
        else:
            st.info("Você não se encaixa nesse perfil específico.")
    else:
        st.warning("Preencha todos os campos primeiro!")