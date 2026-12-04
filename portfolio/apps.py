import os
from django.apps import AppConfig

class PortfolioConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'portfolio'

    def ready(self):
        # Auto-run migration if on Vercel
        if os.environ.get('VERCEL'):
            try:
                from django.core.management import call_command
                call_command('migrate', interactive=False)
            except Exception as e:
                print("Auto-migrate note:", e)
