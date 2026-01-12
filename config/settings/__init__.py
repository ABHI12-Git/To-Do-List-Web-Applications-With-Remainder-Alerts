import os

ENV = os.environ.get("DJANGO_ENV", "local")  # 'local' or 'prod'

if ENV == "prod":
    from .prod import *
else:
    from .local import *
