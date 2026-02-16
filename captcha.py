import random
import string 
from PIL import Image, ImageDraw, ImageFont, ImageFilter

def gerar_texto(tamanho=5):

    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=tamanho))

def gerar_captcha(texto):
    largura, altura = 200, 70
    imagem = Image.new('RGB', (largura, altura), (255, 255, 255))
    draw = ImageDraw.Draw(imagem)

    try:
        fonte = ImageFont.truetype("arial.ttf", 40)
    except:
        fonte = ImageFont.load_default()

    for i, letra in enumerate(texto):
        x = 20 + i * 30
        y = random.randint(5, 20)
        draw.text((x, y), letra, font=fonte, fill=(0, 0, 0))

    
    for _ in range(5):
        x1 = random.randint(0, largura)
        y1 = random.randint(0, altura)
        x2 = random.randint(0, largura)
        y2 = random.randint(0, altura)
        draw.line((x1, y1, x2, y2), fill=(150, 150, 150), width=2)

    imagem = imagem.filter(ImageFilter.GaussianBlur(1))
    return imagem

    