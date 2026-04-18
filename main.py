from concurrent.futures import ThreadPoolExecutor
import random
from colorama import Fore, init
import cloudscraper
init()
banner=""" ▄▄ • ▄• ▄▌ ▐ ▄ .▄▄ ·   ▄▄▌        ▄▄▌     ▌ ▐·▪  ▄▄▄ .▄▄▌ ▐ ▄▌▄▄▄▄·       ▄▄▄▄▄
▐█ ▀ ▪█▪██▌•█▌▐█▐█ ▀.   ██•   ▄█▀▄ ██•    ▪█·█▌██ ▀▄.▀·██· █▌▐█▐█ ▀█▪ ▄█▀▄ •██  
▄█ ▀█▄█▌▐█▌▐█▐▐▌▄▀▀▀█▄  ██▪  ▐█▌.▐▌██▪    ▐█▐█•▐█·▐▀▀▪▄██▪▐█▐▐▌▐█▀▀█▄▐█▌.▐▌ ▐█.▪
▐█▄▪▐█▐█▄█▌██▐█▌▐█▄▪▐█  ▐█▌▐▌▐█▌.▐▌▐█▌▐▌   ███ ▐█▌▐█▄▄▌▐█▌██▐█▌██▄▪▐█▐█▌.▐▌ ▐█▌·
·▀▀▀▀  ▀▀▀ ▀▀ █▪ ▀▀▀▀ ▀ .▀▀▀  ▀█▄▀▪.▀▀▀   . ▀  ▀▀▀ ▀▀▀  ▀▀▀▀ ▀▪·▀▀▀▀  ▀█▄▀▪ ▀▀▀ 
"""
print(banner)
url = input("coloque o seu perfil guns.lol > ")
print(Fore.GREEN + "Sucesso: Iniciando bot para o perfil " + url + "!")
headers = {
    #"cookie": "security_token=6d647174d809ee80e2ad14f80fe07cb5c2c1517d5ea72a7401b403eb5ead5c2e",
    "accept": "*/*",
    "accept-language": "?0; Mobile",
    "cache-control": "no-cache",
    "origin": "https://guns.lol",
    "pragma": "no-cache",
    "referer": "https://guns.lol/"+url,
    "sec-ch-ua": "\"Not/A)Brand\";v=\"8\", \"Chromium\";v=\"126\", \"Google Chrome\";v=\"126\"",
    "sec-ch-ua-arch": "\"x86\"",
    "sec-ch-ua-bitness": "\"64\"",
    "sec-ch-ua-full-version": "\"126.0.6478.127\"",
    "sec-ch-ua-full-version-list": "\"Not/A)Brand\";v=\"8.0.0.0\", \"Chromium\";v=\"126.0.6478.127\", \"Google Chrome\";v=\"126.0.6478.127\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-model": "\"\"",
    "sec-ch-ua-platform": "\"Windows\"",
    "sec-ch-ua-platform-version": "\"15.0.0\"",
    "sec-fetch-dest": "document",
    "sec-fetch-mode": "navigate",
    "sec-fetch-site": "same-origin",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
}
views = 0
def test():
    global url, headers, views
    while True:
        prox = random.choice(open("proxies.txt").read().splitlines())
        proxy = "http://" + prox
        proxyDict = {
            "http": proxy,
            "https": proxy
        }
        try:
            scraper = cloudscraper.create_scraper(delay=10)
            # print("https://cfx.re/join/"+test)
            response = scraper.post("https://guns.lol/api/view/"+url, headers=headers, proxies=proxyDict)
            print(f"Status: {response.status_code}")
            if response.status_code == 200:
                views+=1
                print("Vues total : "+str(views))
        except Exception as e:
            print(f"Erro: {e}")

with ThreadPoolExecutor(max_workers=301) as exc:
    for i in range(300):
        exc.submit(test)