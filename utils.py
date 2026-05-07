import os
from IPython.display import  Image, display
from dotenv import load_dotenv
load_dotenv()

MODEL = "gpt-4.1-nano"

def get_env(name: str) -> str:
    """Get an environment variable."""
    value = os.getenv(name)
    if value is None:
        raise ValueError(f"Environment variable '{name}' not found.")
    return value

def gen_image_graph(graph):

    try:
        # 1. Gera os bytes da imagem PNG a partir do grafo
        image_data = graph.graph.get_graph().draw_mermaid_png()
        
        # 2. Define o nome do arquivo
        caminho_arquivo = "./assets/grafo_agente.png"
        
        # 3. Abre (ou cria) o arquivo em modo binário de escrita ("wb") e salva
        with open(caminho_arquivo, "wb") as f:
            f.write(image_data)
            
        print(f"✅ Sucesso! O diagrama do grafo foi salvo no arquivo: '{caminho_arquivo}'.")

    except Exception as e:
        print(f"Erro ao tentar gerar ou salvar o PNG do Mermaid: {e}")
        print("\nCertifique-se de que a sua versão do LangGraph possui o método `.draw_mermaid_png()`.")
        print("Como alternativa, use `.draw_mermaid()` para obter a string e visualizar externamente.")