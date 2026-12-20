from bs4 import BeautifulSoup
import lxml
import requests
import re

url = requests.get("https://gamefa.com/1103546/the-100-best-playstation-games-of-all-time/").text

site = BeautifulSoup(url, "lxml")
targets = site.find_all(name="h2",class_="wp-block-heading")

pattern_to_remove = r"^[۰-۹]+\.\s*"

for a in range(100,0,-1):
        cleaned_text = re.sub(pattern_to_remove, '', targets[a-1].get_text())
        with open("Data.txt","a") as file:
                if a==100 :
                        file.write(f"{100-a+1}) {cleaned_text}")
                else:
                        file.write(f"\n{100-a+1}) {cleaned_text}")
