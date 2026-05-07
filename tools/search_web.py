import threading
from duckduckgo_search import DDGS

class SearchWeDuckDuckGo:
    _instance = None
    _lock = threading.Lock()  # Trava para garantir Thread-Safety em concorrência

    def __new__(cls, *args, **kwargs):
        # Double-Checked Locking
        if not cls._instance:
            with cls._lock:
                if not cls._instance:
                    cls._instance = super(SearchWeDuckDuckGo, cls).__new__(cls)
                    # Inicializamos as variáveis de estado apenas uma vez
                    cls._instance._initialize()
        return cls._instance

    def _initialize(self):
        """Método privado para inicializar a sessão do DDGS."""
        print("[Singleton] Inicializando o cliente DuckDuckGo pela primeira vez...")
        # Instancia o DDGS apenas uma vez e mantém a sessão (connection pool) aberta
        self.client = DDGS()

    def search(self, query: str, max_results: int = 5) -> list[dict]:
        """Executa a busca utilizando a instância única."""
        try:
            print(f"[Busca] Executando query: '{query}'")
            # Convertendo o gerador para lista e retornando
            return list(self.client.text(query, max_results=max_results))
        except Exception as e:
            print(f"[Erro] Falha na busca com DuckDuckGo: {e}")
            return []
        
search = SearchWeDuckDuckGo()

