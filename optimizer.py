import os
import argparse
from PIL import Image
import logging

# Configuração do logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def optimize_image(input_path, output_path, quality=85, max_width=None):
    """
    Otimiza uma única imagem (comprime e opcionalmente redimensiona).
    """
    try:
        with Image.open(input_path) as img:
            # 1. Redimensionamento opcional
            if max_width and img.width > max_width:
                ratio = max_width / float(img.width)
                new_height = int(float(img.height) * float(ratio))
                img = img.resize((max_width, new_height), Image.Resampling.LANCZOS)
                logging.info(f"Redimensionado '{input_path}' para {max_width}px de largura.")

            # 2. Otimização e compressão
            logging.info(f"Otimizando '{input_path}' com qualidade {quality}...")
            img.save(output_path, optimize=True, quality=quality)

            # 3. Comparação de tamanho
            original_size = os.path.getsize(input_path) / 1024  # em KB
            new_size = os.path.getsize(output_path) / 1024      # em KB
            reduction = (1 - (new_size / original_size)) * 100

            logging.info(f"Sucesso! Tamanho: {original_size:.2f} KB -> {new_size:.2f} KB ({reduction:.2f}% de redução).\n")

    except FileNotFoundError:
        logging.error(f"Arquivo de entrada não encontrado: {input_path}")
    except Exception as e:
        logging.error(f"Não foi possível otimizar a imagem {input_path}: {e}")

def main():
    # Configuração dos argumentos de linha de comando
    parser = argparse.ArgumentParser(description="Otimizador de Imagens em Lote.")
    parser.add_argument('--input', type=str, default='input_images', help="Pasta com as imagens originais.")
    parser.add_argument('--output', type=str, default='output_images', help="Pasta para salvar as imagens otimizadas.")
    parser.add_argument('--quality', type=int, default=85, help="Qualidade da compressão JPEG (1-95).")
    parser.add_argument('--max-width', type=int, default=None, help="Largura máxima para redimensionamento (opcional).")
    args = parser.parse_args()

    # Cria a pasta de saída se ela não existir
    if not os.path.exists(args.output):
        os.makedirs(args.output)

    # Processa cada arquivo na pasta de entrada
    for filename in os.listdir(args.input):
        if filename.lower().endswith(('.png', '.jpg', '.jpeg')):
            input_file = os.path.join(args.input, filename)
            output_file = os.path.join(args.output, filename)
            optimize_image(input_file, output_file, args.quality, args.max_width)

if __name__ == '__main__':
    main()