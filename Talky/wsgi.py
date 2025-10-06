"""
WSGI config for Talky project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/5.2/howto/deployment/wsgi/
"""

import os

from django.core.wsgi import get_wsgi_application
from channels.routing import ProtocolTypeRouter, URLRouter
import main.routing

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Talky.settings')

application = ProtocolTypeRouter({
    "http": get_wsgi_application(),
    "websocket":URLRouter(main.routing.websocket_urlpatterns),
})


