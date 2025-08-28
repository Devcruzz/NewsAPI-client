import requests
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("API_KEY")
# print(api_key)

# Consumindo os dados da api
def get_news_from_api(api_key, content, pagesLimit):
    try:
        fixed_param = {
            "sortBy": "popularity",
            "language": "pt"}
        
        base_url = "https://newsapi.org/v2/everything?apiKey="
        url_modified = (
            f"{base_url}{api_key}"
            f"&sortBy={fixed_param['sortBy']}"
            f"&language={fixed_param['language']}"
            f"&q={content}&pageSize={pagesLimit}"
        )        
        response = requests.get(url_modified)
        
        #TRATAMENTO DE ERROS
        if response.status_code == 200:
            return response.json()
        elif response.status_code == 401:
            return {"erro": "API Key inválida ou não fornecida."}
        elif response.status_code == 404:
            return {"erro": "Página não encontrada."}
        elif response.status_code == 429:
            return {"erro": "Muitas requisições. Tente novamente mais tarde."}
        else:
            return {"erro": f"Erro inesperado: {response.status_code}"}
        
    except requests.exceptions.Timeout:
        return {"erro": "A requisição demorou muito (timeout)."}
    except requests.exceptions.ConnectionError:
        return {"erro": "Falha de conexão. Verifique sua internet."}
    except Exception as e:
        return {"erro": f"Ocorreu um erro: {e}"}
       
       
# print(get_news_from_api(api_key, resource, pagesLimit))
def get_news(content, pagesLimit):
    news_data = get_news_from_api(api_key, content, pagesLimit)
    
    
    if "articles" not in news_data:
        print("Erro ao obter notícias:", news_data)
        return
    
    for artigo in news_data["articles"]:
        result_filter_content = {
            "título": artigo.get("title"),
            "descrição": artigo.get("description"),
            "url": artigo.get("url"),
            "fonte": artigo.get("source", {}).get("name"),
            "autor": artigo.get("author"),
            "data_publicacao": artigo.get("publishedAt"),
            "conteudo": artigo.get("content")
        }

        for key, value in result_filter_content.items():
            print(f"{key}: {value}")
        print("-" * 50 + "\n")

