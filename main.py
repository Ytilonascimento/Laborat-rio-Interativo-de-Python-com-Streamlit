import streamlit as st
import re
import random

# Configuração da página
st.set_page_config(page_title="Laboratório Ytilo Nascimento", layout="wide")

st.title("🚀 Painel Interativo de Python")
st.write("Bem-vindos! Este painel reúne todos os exercícios de funções e coleções de dados.")

# --- 1. FUNÇÕES DE LÓGICA (BACKEND) ---

def calcular_imc(peso, altura):
    imc = peso / (altura ** 2)
    if imc < 18.5: return imc, "Abaixo do peso"
    elif 18.5 <= imc < 25: return imc, "Peso ideal"
    else: return imc, "Acima do peso"

def converter_celsius_fahrenheit(c):
    return (c * 1.8) + 32

def analisar_texto_dicionario(texto):
    analise = {"Maiúsculas": 0, "Minúsculas": 0, "Espaços": 0, "Números": 0}
    for char in texto:
        if char.isupper(): analise["Maiúsculas"] += 1
        elif char.islower(): analise["Minúsculas"] += 1
        elif char.isspace(): analise["Espaços"] += 1
        elif char.isdigit(): analise["Números"] += 1
    return analise

# --- 2. MENU LATERAL ---

menu = st.sidebar.selectbox("Escolha o Exercício", [
    "Saudação e Calculadoras", 
    "Classificador de Triângulos", 
    "Análise de Texto (Dicionários & For)", 
    "Listas (Histórico)", 
    "Tuplas (Imutáveis)",
    "Validador de Senha", 
    "Tabuada",
    "Jogo da Adivinhação"
])

# --- 3. TELAS DO PROGRAMA ---

if menu == "Saudação e Calculadoras":
    st.header("👋 Saudações e Conversões")
    nome = st.text_input("Digite seu nome:")
    if nome: st.success(f"Olá, {nome}!")

    st.divider()
    
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("⚖️ Calculadora de IMC")
        p = st.number_input("Peso (kg):", value=70.0)
        a = st.number_input("Altura (m):", value=1.75)
        res_imc, classe = calcular_imc(p, a)
        st.metric("Seu IMC", f"{res_imc:.2f}")
        st.info(f"Classificação: {classe}")

    with col2:
        st.subheader("🌡️ Conversor de Temperatura")
        celsius = st.number_input("Graus Celsius (°C):", value=30.0)
        st.metric("Fahrenheit", f"{converter_celsius_fahrenheit(celsius):.1f} °F")

elif menu == "Classificador de Triângulos":
    st.header("📐 Classificador de Triângulos")
    t1 = st.number_input("Lado 1", value=10)
    t2 = st.number_input("Lado 2", value=10)
    t3 = st.number_input("Lado 3", value=10)
    if t1 == t2 == t3: st.info("Equilátero")
    elif t1 == t2 or t1 == t3 or t2 == t3: st.info("Isósceles")
    else: st.info("Escaleno")

elif menu == "Análise de Texto (Dicionários & For)":
    st.header("📖 Dicionários e Iteração (For)")
    txt = st.text_area("Digite um texto para analisar:")
    if txt:
        res = analisar_texto_dicionario(txt)
        st.write("Resultado em formato de Dicionário:", res)
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Maiúsc.", res["Maiúsculas"])
        c2.metric("Minúsc.", res["Minúsculas"])
        c3.metric("Espaços", res["Espaços"])
        c4.metric("Números", res["Números"])

elif menu == "Listas (Histórico)":
    st.header("📜 Listas Dinâmicas")
    if 'lista' not in st.session_state: st.session_state.lista = []
    item = st.text_input("Adicionar à lista:")
    if st.button("Salvar"):
        st.session_state.lista.append(item)
    st.write("Conteúdo da Lista:", st.session_state.lista)
    if st.button("Limpar"): st.session_state.lista = []

elif menu == "Tuplas (Imutáveis)":
    st.header("🔒 Tuplas")
    st.write("Exemplo de dados imutáveis (Coordenadas)")
    coord = (-23.5505, -46.6333)
    st.code(f"tupla_coord = {coord}")
    st.write(f"Latitude fixa: {coord[0]}")

elif menu == "Validador de Senha":
    st.header("🔐 Validador de Senha")
    pw = st.text_input("Senha:", type="password")
    if pw:
        # Requisitos mínimos: 8 caracteres, maiúscula e número
        valida = (len(pw) >= 8 and re.search("[A-Z]", pw) and re.search("[0-9]", pw))
        if valida: st.success("Senha Forte")
        else: st.error("Senha Fraca (Mínimo 8 caracteres, 1 maiúscula e 1 número)")

elif menu == "Tabuada":
    st.header("🔢 Tabuada com For")
    n = st.number_input("Número:", value=5)
    for i in range(1, 11):
        st.write(f"{n} x {i} = **{n*i}**")

elif menu == "Jogo da Adivinhação":
    st.header("🎲 Jogo da Adivinhação")
    if 'secret' not in st.session_state: st.session_state.secret = random.randint(1, 100)
    palpite = st.number_input("Chute um número (1-100):", step=1, value=50)
    if st.button("Verificar"):
        if palpite == st.session_state.secret:
            st.balloons()
            st.success("Acertou! O número era " + str(st.session_state.secret))
            st.session_state.secret = random.randint(1, 100) # Reseta o jogo
        elif palpite < st.session_state.secret: st.warning("Maior!")
        else: st.warning("Menor!")