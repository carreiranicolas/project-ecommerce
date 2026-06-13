from django.db import models

# Create your models here.

#Depois de criar um model:

'''
python manage.py makemigrations

python manage.py migrate

depois vai no admin do app e usa:

from .models import Produto

admin.site.register(Produto)

'''

from PIL import Image
import os
from django.conf import settings
from django.utils.text import slugify
from utils import functions

class Produto(models.Model):
    nome = models.CharField(max_length=255)
    descricao_curta = models.TextField(max_length=255)
    descricao_longa = models.TextField()
    imagem = models.ImageField(upload_to='produto/imagens/%Y/%m', blank=True, null=True)
    slug = models.SlugField(unique=True, blank=True, null=True)
    preco_marketing = models.FloatField(verbose_name='Preço')
    preco_marketing_promocional = models.FloatField(default=0, verbose_name='Preço promo')
    tipo = models.CharField(
        default='V',
        max_length=1,
        choices=(
            ('V', 'Variavel'),
            ('S', 'Simples')
        ))
    

    def get_preco_formatado(self):
        return functions.formata_preco(self.preco_marketing)
    
    get_preco_formatado.short_description = 'Preço' 

    def get_preco_promocional_formatado(self):
        return functions.formata_preco(self.preco_marketing_promocional)
    
    get_preco_promocional_formatado.short_description = 'Preço Promocional'
    
    @staticmethod
    def resize_image(img, new_width=800):

        # Monta o caminho físico da imagem

        img_full_path = os.path.join(settings.MEDIA_ROOT, img.name)

        # ABre a imagem usando pillow

        img_pil = Image.open(img_full_path)

        # Pega as dimensoes originais da imagem
        original_width, original_height = img_pil.size

        # Verificação para evitar que haja o aumento de imagens pequenas
        #OBS: o aumento de imagem pequenas pode prejudicar a qualidade dela

        if original_width <= new_width:
            print('retornando, largura original menor ou igual que nova largura')
            img_pil.close()
            return
        
        # Calcula a nova altura proporcial com a nova largura (regra de 3)

        new_height = round((new_width * original_height)/ original_width)

        new_img = img_pil.resize((new_width, new_height), Image.LANCZOS)

        new_img.save(
            img_full_path,
            optimize=True,
            quality=50
        )
        
        print('imagem redimencionada')
    
    def save(self, *args, **kwargs): #método para redimensionar a imagem
        
        if self.pk is None:
            super().save(*args, **kwargs)


        if not self.slug:
            slug = f'{slugify(self.nome)}-{self.pk}'
            self.slug = slug
        

        super().save(*args, **kwargs)

        max_image_size = 800

        if self.imagem:
            self.resize_image(self.imagem, max_image_size)
    
    def __str__(self):
        return self.nome #Ao cadastrar, vai exibir o nome do produto. Isso pode ser visto no admin


class Variacao(models.Model):

    # Cada variação pertence a somente 1 produto e cada produto possui 1 ou n variacoes

    produto = models.ForeignKey(Produto, on_delete=models.CASCADE) #Quando deletamos o produt
    # todas as variações seram apagadas


    nome = models.CharField(max_length=50, blank=True, null=True)
    preco = models.FloatField()
    preco_promocional = models.FloatField(default=0)
    estoque = models.PositiveIntegerField(default=1)

    def __str__(self):
        return self.nome or self.produto.nome
    
    class Meta:
        verbose_name = 'Variação'
        verbose_name_plural = 'Variações' #Quando o model sobe pro admin, ele fica no plural
        # então isso muda o nome