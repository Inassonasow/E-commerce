from django.apps import AppConfig


class OrdersConfig(AppConfig):
    """
    Configuration de l'application Orders
    Gère la gestion des commandes et du panier d'achat
    """
    
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'orders'
    verbose_name = 'Gestion des commandes'
    
    def ready(self):
        """
        Code exécuté au démarrage de l'application
        Peut être utilisé pour initialiser des signaux ou des tâches
        """
        try:
            # Importer les signaux si nécessaire
            import orders.signals
        except ImportError:
            pass
