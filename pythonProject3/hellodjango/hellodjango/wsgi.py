"""
WSGI config for hellodjango project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/2.2/howto/deployment/wsgi/
"""

import os

from django.core.wsgi import get_wsgi_application
#项目运行在WSGI兼容Web服务器上的入口文件。
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hellodjango.settings')

application = get_wsgi_application()
