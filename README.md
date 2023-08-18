# Otimizador de Imagens com Python

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python)
![Pillow](https://img.shields.io/badge/Pillow-10.3-blue)

Um script de automação em Python que processa um lote de imagens de uma pasta, as comprime para reduzir o tamanho do arquivo e, opcionalmente, as redimensiona para uma largura máxima, salvando os resultados em uma nova pasta.

## ✨ Features

-   **Processamento em Lote:** Otimiza todas as imagens (`.jpg`, `.jpeg`, `.png`) de uma pasta de entrada.
-   **Compressão com Qualidade Ajustável:** Permite definir o nível de qualidade da compressão JPEG (padrão 85).
-   **Redimensionamento Inteligente:** Permite definir uma largura máxima para as imagens. A altura é ajustada automaticamente para manter a proporção.
-   **Controle via Linha de Comando:** Utiliza `argparse` para permitir a customização de pastas e configurações via terminal.
-   **Feedback Detalhado:** Exibe o progresso e a porcentagem de redução de tamanho de cada imagem processada.

## 📦 Instalação e Configuração

1.  **Clone o repositório e configure o ambiente:**
    ```bash
    git clone <URL_DO_SEU_REPOSITORIO>
    cd script-otimizador-imagens-python
    python -m venv venv
    .\venv\Scripts\Activate
    ```

2.  **Instale as dependências:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Prepare as imagens:**
    -   Crie uma pasta chamada `input_images` na raiz do projeto.
    -   Adicione algumas imagens (JPG ou PNG) dentro desta pasta.

## ▶️ Como Executar

Use o terminal, com o ambiente virtual ativo, para rodar o script.

### Uso Básico
Usa as pastas padrão (`input_images`, `output_images`) e qualidade 85.
```bash
python optimizer.py