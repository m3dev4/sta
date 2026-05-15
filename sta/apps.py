from django.apps import AppConfig


class StaConfig(AppConfig):
    name = 'sta'
    
    def ready(self):
        import sta.signal
    

