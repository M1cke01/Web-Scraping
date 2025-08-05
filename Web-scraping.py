#!/usr/bin/env python
# coding: utf-8

# # Intro

# Scrapers/Crawlers/Bots
# 
# Se utilizan para extraer información de forma automática
# 
# - Inspección (Chrome Dev Tools)
# - Obtención de HTML (selenium)
# - Búsqueda de Tag (BeautifulSoup)
# - Scrapear
#    - Texto
#    - Link
#    - Archivo

# https://pypi.org/project/beautifulsoup4/

# In[2]:


pip install beautifulsoup4


# In[4]:


pip install selenium


# # Scrapear listado de productos

# In[130]:


from selenium import webdriver
from bs4 import BeautifulSoup

webdriver = webdriver.Chrome()

def get_product_list():
    #Usar url de los productos que quieres
    url = "https://listado.mercadolibre.com.mx/hammond-collection#D[A:hammond%20collection]"
    webdriver.get(url)

    soup = BeautifulSoup(webdriver.page_source, "lxml")
    #doble click a la clase, copiar y pergar
    a_class = "poly-component__title"
    a_tags = soup.find_all("a", class_=a_class)

    for a in a_tags:
            print("titulo: ", a.text.replace("\n", ""))
            print("link: ", a.get("href"))
            print("\n")

get_product_list()

#webdriver.close()


# In[2]:


from selenium import webdriver
from bs4 import BeautifulSoup

webdriver = webdriver.Chrome()


# In[3]:


url = "https://listado.mercadolibre.com.mx/hammond-collection#D[A:hammond%20collection]"
webdriver.get(url)


# In[4]:


webdriver.page_source


# In[5]:


soup = BeautifulSoup(webdriver.page_source, "lxml")


# In[6]:


soup


# In[10]:


a_class = "poly-component__title"
a_tags = soup.find_all("a", class_=a_class)


# In[11]:


a_tags


# In[12]:


for a in a_tags:
            print("titulo: ", a.text.replace("\n", ""))
            print("link: ", a.get("href"))
            print("\n")


# # Scrapear detalle de los productos

# In[144]:


from selenium import webdriver
from bs4 import BeautifulSoup

driver = webdriver.Chrome()

def get_product_list():
    #Usar url de los productos que quieres
    url = "https://listado.mercadolibre.com.mx/hammond-collection#D[A:hammond%20collection]"
    driver.get(url)

    soup = BeautifulSoup(driver.page_source, "lxml")
    #doble click a la clase, copiar y pergar
    a_class = "poly-component__title"
    a_tags = soup.find_all("a", class_=a_class)

    for a in a_tags:
        title = a.text.replace("\n", "")
        link = a.get("href")
        print("titulo: ", title)
        print("link: ", link)
        print("\n")

        detail_link = "https://listado.mercadolibre.com.mx" + link if "https" not in link else link
        get_details(detail_link)

def get_details(url):
    driver.get(url)
    soup = BeautifulSoup(driver.page_source, "lxml")

    price_class = "andes-money-amount__fraction"
    price = float(soup.find("span", class_=price_class).text.replace("$", "").replace(",", ""))
    print("price: ", price)

    #Utilice class porque mercadolibre no usa ID pero amazon si, solo cambie el id por class
    description_class = "ui-pdp-collapsable__container"
    description = soup.find("div", class_=description_class).text
    print("description: ", description)

get_product_list()

#driver.close()


# In[88]:


link = "https://www.mercadolibre.com.mx/jurassic-world-velociraptor-tiger-jp2--hammond-collection/up/MLMU3306863516#polycard_client=search-nordic&searchVariation=MLMU3306863516&wid=MLM3844596612&position=4&search_layout=grid&type=product&tracking_id=49db1b66-cb21-40aa-8f14-83d1dfb8a9e3&sid=search"


# In[90]:


detail_link = "https://www.mercadolibre.com.mx" + link if "https" not in link else link


# In[91]:


detail_link


# In[92]:


url = detail_link


# In[93]:


url


# In[22]:


from selenium import webdriver
driver = webdriver.Chrome()
driver.get(url)


# In[23]:


soup = BeautifulSoup(driver.page_source, "lxml")


# In[24]:


soup


# In[25]:


price_class = "andes-money-amount__fraction"
price = float(soup.find("span", class_=price_class).text.replace("$", "").replace(",", ""))
print("price: ", price)


# In[ ]:


price_class = "andes-money-amount__fraction"
soup.find("span", class_=price_class)


# In[ ]:


soup.find("span", class_=price_class).text


# In[19]:


soup.find("span", class_=price_class).text.replace("$", "").replace(",", "")


# In[20]:


float(soup.find("span", class_=price_class).text.replace("$", "").replace(",", ""))


# In[21]:


description_class = "ui-pdp-collapsable__container"
soup.find("div", class_=description_class)


# In[124]:


description_class = "ui-pdp-collapsable__container"
soup.find("div", class_=description_class).text


# In[126]:


description_class = "ui-pdp-collapsable__container"
description = soup.find("div", class_=description_class).text
print("description: ", description)


# In[ ]:




