# 🔢 Reconhecedor de Dígitos com TensorFlow

Um projeto completo de reconhecimento de dígitos manuscritos utilizando TensorFlow e Keras, com interface interativa em Streamlit.

## 📋 Sobre o Projeto

Este projeto implementa uma rede neural para reconhecer dígitos manuscritos (0-9) utilizando o famoso dataset MNIST. O sistema é composto por duas partes principais:

1. **Treinamento do Modelo** (`model_training.ipynb`): Notebook Jupyter que treina a rede neural
2. **Aplicação Web** (`app.py`): Interface Streamlit para fazer predições em tempo real

## ✨ Características

- 🎯 Acurácia de ~97% no conjunto de teste
- 📊 Visualização de probabilidades para cada dígito
- 🖼️ Pré-processamento automático de imagens
- 🎨 Interface moderna e intuitiva
- 📈 Gráficos de distribuição de probabilidades
- 🔄 Suporte para diferentes formatos de imagem (PNG, JPG, JPEG)

## 🏗️ Arquitetura do Modelo

A rede neural utiliza a seguinte arquitetura:

```
1. Flatten Layer (28x28 → 784 neurônios)
2. Dense Layer (128 neurônios, ativação ReLU)
3. Dropout Layer (20% para prevenir overfitting)
4. Output Layer (10 neurônios para classificação)
```

**Parâmetros de Treinamento:**
- Otimizador: Adam
- Função de Perda: Sparse Categorical Crossentropy
- Épocas: 5
- Batch Size: 32
- Validação: 10% dos dados de treino

## 🚀 Como Usar

### Pré-requisitos

- Python 3.8 ou superior
- pip (gerenciador de pacotes Python)

### Instalação

1. **Clone ou baixe o repositório**

2. **Crie um ambiente virtual (recomendado)**
   ```bash
   python -m venv venv
   ```

3. **Ative o ambiente virtual**
   
   Windows:
   ```bash
   venv\Scripts\activate
   ```
   
   Linux/Mac:
   ```bash
   source venv/bin/activate
   ```

4. **Instale as dependências**
   ```bash
   pip install -r requirements.txt
   ```

### Executando a Aplicação

1. **Inicie a aplicação Streamlit**
   ```bash
   streamlit run app.py
   ```

2. **Acesse no navegador**
   - O aplicativo abrirá automaticamente em `http://localhost:8501`
   - Caso não abra, acesse o endereço manualmente

3. **Faça upload de uma imagem**
   - Clique em "Browse files" ou arraste uma imagem
   - Aguarde o processamento
   - Veja o resultado da predição!

## 📁 Estrutura do Projeto

```
image analysis/
│
├── model_training.ipynb      # Notebook de treinamento do modelo
├── app.py                     # Aplicação Streamlit
├── modelo_mnist.keras         # Modelo treinado (97% acurácia)
├── requirements.txt           # Dependências do projeto
├── README.md                  # Este arquivo
│
└── train_image_*.png          # Imagens de exemplo para teste
```

## 📦 Dependências

- **streamlit**: Framework para aplicações web
- **tensorflow**: Framework de deep learning
- **numpy**: Computação numérica
- **Pillow**: Processamento de imagens
- **matplotlib**: Visualização de dados

## 🎓 Treinamento do Modelo

Se desejar retreinar o modelo:

1. Abra o notebook `model_training.ipynb`
2. Execute todas as células sequencialmente
3. O modelo será salvo como `modelo_mnist.keras`

**Métricas de Treinamento:**
- Acurácia de Treinamento: ~97.6%
- Acurácia de Validação: ~97.9%
- Acurácia de Teste: ~97.3%

## 💡 Dicas para Melhores Resultados

- ✅ Use imagens com **fundo claro** e **dígito escuro** (ou vice-versa)
- ✅ O dígito deve estar **centralizado**
- ✅ Apenas **um dígito** por imagem
- ✅ Evite imagens muito complexas ou com ruído
- ✅ Dígitos manuscritos funcionam melhor que dígitos digitais

## 🖼️ Imagens de Exemplo

O projeto inclui várias imagens de exemplo (`train_image_*.png`) que você pode usar para testar a aplicação.

## 🔄 Processamento de Imagens

A aplicação realiza automaticamente:

1. Conversão para escala de cinza
2. Redimensionamento para 28x28 pixels
3. Inversão de cores (se necessário)
4. Normalização dos valores (0-1)
5. Formatação para o modelo

## 📊 Interface da Aplicação

A interface está dividida em duas colunas:

**Coluna Esquerda:**
- Imagem original enviada
- Imagem processada (28x28)

**Coluna Direita:**
- Dígito predito com nível de confiança
- Gráfico de barras com probabilidades
- Tabela detalhada de todas as probabilidades

## 🛠️ Tecnologias Utilizadas

- **TensorFlow/Keras**: Construção e treinamento da rede neural
- **Streamlit**: Interface web interativa
- **NumPy**: Manipulação de arrays
- **Pillow**: Processamento de imagens
- **Matplotlib**: Visualização de dados

## 📚 Dataset

O projeto utiliza o **MNIST** (Modified National Institute of Standards and Technology):
- 60.000 imagens de treino
- 10.000 imagens de teste
- Dígitos manuscritos de 0 a 9
- Imagens 28x28 pixels em escala de cinza

## 🎯 Casos de Uso

- 📝 Reconhecimento de dígitos em formulários
- 📬 Leitura de CEPs e códigos postais
- 🏦 Processamento de cheques bancários
- 📊 Digitalização de documentos numéricos
- 🎓 Aprendizado de machine learning e deep learning

## 🤝 Contribuições

Este é um projeto educacional desenvolvido como parte do curso de TensorFlow. Sugestões e melhorias são bem-vindas!

## 📝 Licença

Este projeto é para fins educacionais.

## 👨‍💻 Autor

Desenvolvido como parte do curso de TensorFlow.

---

**Feito com ❤️ e TensorFlow**

---

# 🔢 Handwritten Digit Recognizer with TensorFlow

A complete handwritten digit recognition project using TensorFlow and Keras, featuring an interactive Streamlit interface.

## 📋 About the Project

This project implements a neural network to recognize handwritten digits (0-9) using the famous MNIST dataset. The system consists of two main parts:

1. **Model Training** (`model_training.ipynb`): Jupyter notebook that trains the neural network
2. **Web Application** (`app.py`): Streamlit interface for real-time predictions

## ✨ Features

- 🎯 ~97% accuracy on test set
- 📊 Probability visualization for each digit
- 🖼️ Automatic image preprocessing
- 🎨 Modern and intuitive interface
- 📈 Probability distribution charts
- 🔄 Support for different image formats (PNG, JPG, JPEG)

## 🏗️ Model Architecture

The neural network uses the following architecture:

```
1. Flatten Layer (28x28 → 784 neurons)
2. Dense Layer (128 neurons, ReLU activation)
3. Dropout Layer (20% to prevent overfitting)
4. Output Layer (10 neurons for classification)
```

**Training Parameters:**
- Optimizer: Adam
- Loss Function: Sparse Categorical Crossentropy
- Epochs: 5
- Batch Size: 32
- Validation: 10% of training data

## 🚀 How to Use

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Clone or download the repository**

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**
   
   Windows:
   ```bash
   venv\Scripts\activate
   ```
   
   Linux/Mac:
   ```bash
   source venv/bin/activate
   ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application

1. **Start the Streamlit application**
   ```bash
   streamlit run app.py
   ```

2. **Access in browser**
   - The app will automatically open at `http://localhost:8501`
   - If it doesn't open, access the address manually

3. **Upload an image**
   - Click "Browse files" or drag an image
   - Wait for processing
   - See the prediction result!

## 📁 Project Structure

```
image analysis/
│
├── model_training.ipynb      # Model training notebook
├── app.py                     # Streamlit application
├── modelo_mnist.keras         # Trained model (97% accuracy)
├── requirements.txt           # Project dependencies
├── README.md                  # This file
│
└── train_image_*.png          # Sample images for testing
```

## 📦 Dependencies

- **streamlit**: Web application framework
- **tensorflow**: Deep learning framework
- **numpy**: Numerical computing
- **Pillow**: Image processing
- **matplotlib**: Data visualization

## 🎓 Model Training

If you want to retrain the model:

1. Open the notebook `model_training.ipynb`
2. Execute all cells sequentially
3. The model will be saved as `modelo_mnist.keras`

**Training Metrics:**
- Training Accuracy: ~97.6%
- Validation Accuracy: ~97.9%
- Test Accuracy: ~97.3%

## 💡 Tips for Best Results

- ✅ Use images with **light background** and **dark digit** (or vice versa)
- ✅ The digit should be **centered**
- ✅ Only **one digit** per image
- ✅ Avoid overly complex or noisy images
- ✅ Handwritten digits work better than digital digits

## 🖼️ Sample Images

The project includes several sample images (`train_image_*.png`) that you can use to test the application.

## 🔄 Image Processing

The application automatically performs:

1. Conversion to grayscale
2. Resizing to 28x28 pixels
3. Color inversion (if necessary)
4. Value normalization (0-1)
5. Formatting for the model

## 📊 Application Interface

The interface is divided into two columns:

**Left Column:**
- Original uploaded image
- Processed image (28x28)

**Right Column:**
- Predicted digit with confidence level
- Bar chart with probabilities
- Detailed table of all probabilities

## 🛠️ Technologies Used

- **TensorFlow/Keras**: Neural network construction and training
- **Streamlit**: Interactive web interface
- **NumPy**: Array manipulation
- **Pillow**: Image processing
- **Matplotlib**: Data visualization

## 📚 Dataset

The project uses **MNIST** (Modified National Institute of Standards and Technology):
- 60,000 training images
- 10,000 test images
- Handwritten digits from 0 to 9
- 28x28 pixel images in grayscale

## 🎯 Use Cases

- 📝 Digit recognition in forms
- 📬 Reading ZIP codes and postal codes
- 🏦 Bank check processing
- 📊 Digitization of numeric documents
- 🎓 Machine learning and deep learning education

## 🤝 Contributions

This is an educational project developed as part of a TensorFlow course. Suggestions and improvements are welcome!

## 📝 License

This project is for educational purposes.

## 👨‍💻 Author

Developed as part of a TensorFlow course.

---

**Made with ❤️ and TensorFlow**

