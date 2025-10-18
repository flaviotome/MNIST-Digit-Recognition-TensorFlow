import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image
import matplotlib.pyplot as plt

# Configuração da página
st.set_page_config(
    page_title="Reconhecedor de Dígitos",
    page_icon="🔢",
    layout="wide"
)

# Título
st.title("🔢 Reconhecedor de Dígitos com TensorFlow")
st.markdown("### Upload uma imagem de um dígito (0-9) e veja a predição!")

# Carregar o modelo (com cache para não recarregar toda vez)
@st.cache_resource
def carregar_modelo():
    modelo = tf.keras.models.load_model('modelo_mnist.keras')
    return modelo

model = carregar_modelo()

# Função para preparar imagem
def preparar_imagem(img):
    """Prepara a imagem para o formato esperado pelo modelo"""
    # Converter para escala de cinza
    img = img.convert('L')
    
    # Redimensionar para 28x28
    img = img.resize((28, 28))
    
    # Converter para array numpy
    img_array = np.array(img)
    
    # Inverter cores se necessário (MNIST tem fundo preto)
    if np.mean(img_array) > 127:
        img_array = 255 - img_array
    
    # Normalizar
    img_array = img_array / 255.0
    
    # Adicionar dimensão do batch
    img_array = np.expand_dims(img_array, axis=0)
    
    return img_array, img

# Função para fazer predição
def prever_digito(img_preparada):
    """Faz a predição"""
    predictions = model.predict(img_preparada, verbose=0)
    probabilities = tf.nn.softmax(predictions).numpy()[0]
    digito_predito = np.argmax(probabilities)
    confianca = probabilities[digito_predito]
    
    return digito_predito, confianca, probabilities

# Interface de upload
uploaded_file = st.file_uploader(
    "Escolha uma imagem...", 
    type=['png', 'jpg', 'jpeg'],
    help="Faça upload de uma imagem com um dígito manuscrito"
)

# Criar duas colunas
col1, col2 = st.columns(2)

if uploaded_file is not None:
    # Carregar imagem
    image = Image.open(uploaded_file)
    
    # Preparar imagem
    img_preparada, img_processada = preparar_imagem(image)
    
    # Fazer predição
    digito, confianca, probs = prever_digito(img_preparada)
    
    # Mostrar na coluna 1
    with col1:
        st.subheader("📸 Imagem Original")
        st.image(image, use_container_width=True)
        
        st.subheader("🔍 Imagem Processada (28x28)")
        st.image(img_processada, use_container_width=True)
    
    # Mostrar na coluna 2
    with col2:
        st.subheader("🎯 Resultado da Predição")
        
        # Resultado em destaque
        st.markdown(f"""
        <div style='text-align: center; padding: 20px; background-color: #f0f2f6; border-radius: 10px;'>
            <h1 style='color: #1f77b4; font-size: 80px; margin: 0;'>{digito}</h1>
            <p style='font-size: 20px; color: #666;'>Confiança: {confianca*100:.2f}%</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.subheader("📊 Distribuição de Probabilidades")
        
        # Criar gráfico de barras
        fig, ax = plt.subplots(figsize=(10, 4))
        colors = ['#ff6b6b' if i == digito else '#4ecdc4' for i in range(10)]
        bars = ax.bar(range(10), probs, color=colors)
        ax.set_xlabel('Dígito', fontsize=12)
        ax.set_ylabel('Probabilidade', fontsize=12)
        ax.set_xticks(range(10))
        ax.set_ylim([0, 1])
        ax.grid(axis='y', alpha=0.3)
        
        # Adicionar valores nas barras
        for i, (bar, prob) in enumerate(zip(bars, probs)):
            if prob > 0.01:
                ax.text(bar.get_x() + bar.get_width()/2, prob + 0.02, 
                       f'{prob*100:.1f}%', ha='center', fontsize=9)
        
        st.pyplot(fig)
        
        # Tabela com todas as probabilidades
        st.subheader("📋 Detalhamento")
        prob_data = {
            'Dígito': list(range(10)),
            'Probabilidade (%)': [f'{p*100:.2f}%' for p in probs]
        }
        st.dataframe(prob_data, use_container_width=True)

else:
    st.info("👆 Faça upload de uma imagem para começar!")
    
    # Mostrar exemplos
    st.markdown("---")
    st.subheader("💡 Dicas para melhores resultados:")
    st.markdown("""
    - Use imagens com **fundo claro** e **dígito escuro** (ou vice-versa)
    - O dígito deve estar **centralizado**
    - Apenas **um dígito** por imagem
    - Evite imagens muito complexas ou com ruído
    """)
