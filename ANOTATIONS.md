# Anotações sobre o processo de construção do ecommerce 

### Configuração do ambiente

- Primeiro é feita a criação do ambiente virtual

```bash

python -m venv .venv

source .venv/bin/activate
```

- Instalação das dependencias. No nosso caso, usamos
o django, pillow (redimensionar as imagens do ecommerce), python-decouple, debug_toobar

```bash

pip install -r requirements.txt

#OU

pip install django pillow ...

```


- Iniciar o projeto django


```bash

django-admin startproject nome_projeto (normalmente core) .

```


- Criar os apps

```bash

python manage.py startapp (nome app)

```


- Fazer migrações

```bash

python manage.py migrate

```

- Criar o superuser

```bash

python manage.py createsuperuser

```


### Alterando as settings

- Criar o arquivo .env e colocar

```bash

SECRET_KEY='Senha'

DEBUG='TrueOUFalse'

```

- Ir no settings.py e adicionar os seguintes imports

```bash

from decouple import config
from django.contrib.messages import constants
import os

```

- Fazer a alteração das constantes SECRET_KEY e DEBUG no settings.py

```bash

SECRET_KEY = config('SECRET_KEY')
DEBUG = config('DEBUG', cast=bool)

```

- Adicionar a constante INTERNAL_IPS

```bash

INTERNAL_IPS = [
    "127.0.0.1", #Para conseguir usar o debug_toolbar
]

```


- Adicionar os apps que foram criados

```bash

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'produto',
    'pedido',
    'perfil',



    'debug_toolbar'
    
]

```


- Adicionar o debug tool bar nos MIDDLEWARES


```bash

"debug_toolbar.middleware.DebugToolbarMiddleware",

```

- Alterar as configurações de intercionalização

```bash

LANGUAGE_CODE = 'pt-br'

TIME_ZONE = 'America/Sao_Paulo'

USE_I18N = True

USE_TZ = True

```

- Outras configurações

```bash

STATIC_URL = 'static/'
STATIC_ROOT = os.path.join(BASE_DIR, 'static')

STATICFILES_DIRS = [
    os.path.join('templates/static')
]

MEDIA_URL = 'media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')

MESSAGE_TAGS = {
    constants.DEBUG: 'alert-info',
    constants.ERROR: 'alert-danger',
    constants.INFO: 'alert-info',
    constants.SUCCESS: 'alert-success',
    constants.WARNING: 'alert-warning',
}


# Sessão em dias: 60s * 60m * 24h * 1d 

SESSION_COOKIE_AGE = 60 * 60 * 24 * 7 # --> Cada sessão vai durar 7 dias

# Salvar a sessão a cada requisição

SESSION_SAVE_EVERY_REQUEST = False # Tá falso pq vamos pedir ao usuário para salvar (ex: mudou o carrinho de compras)

```

- Ir no arquivo de urls.py dentro do core e adicionar:

```bash

from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('produto.urls')),
    path('perfil/', include('perfil.urls')),
    path('pedido/', include('pedido.urls'))
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

if settings.DEBUG:
    import debug_toolbar

    urlpatterns = [
        path('__debug__/', include(debug_toolbar.urls))
    ] + urlpatterns

```



---

### Criação dos models





