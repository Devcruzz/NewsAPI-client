from functions import get_news

if __name__ == "__main__":
    
    print("-"*10 + "SEJA BEM VINDO AO PORTAL DE NOTÍCIAS" + "-"*10)
    content = input("INFORME O CONTEUDO DE SUA PESQUISA\n")
    pagesLimit = input("INFORME QAUNTIDADE DE NOTICIAS QUE VOCÊ QUE RECEBER\n")
    get_news(content, pagesLimit)
    