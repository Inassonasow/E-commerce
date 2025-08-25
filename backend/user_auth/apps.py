from django.apps import AppConfig


class UserAuthConfig(AppConfig):
    """
    Configuration de l'application UserAuth
    Gère l'authentification et la gestion des utilisateurs
    """
    
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'user_auth'
    verbose_name = 'Authentification utilisateurs'
    
    def ready(self):
        """
        Code exécuté au démarrage de l'application
        Peut être utilisé pour initialiser des signaux ou des tâches
        """
        try:
            # Importer les signaux si nécessaire
            import user_auth.signals
        except ImportError:
            pass
