# FUNDAMENTOS DE COMPUTACIÓN Y PROGRAMACIÓN
# SECCIÓN DEL CURSO: 0-L-9
# PROFESOR DE TEORÍA: ANDRÉS RICE
# PROFESOR DE LABORATORIO: FELIPE REYES
# GRUPO: 2
# INTEGRANTES
# 1.John Franco Tamayo Ramos 21.092.025-0
# 2.Isaac Alejandro Espinoza Barría 21.278.828-7
# 3.Vladimir Vángelis Vidal Lueiza 18.031.181-5
# DESCRIPCIÓN DEL PROGRAMA: PROGRAMA QUE ENTREGA LOS VALORES DE ENTRADAS
# Y NOMBRE DE SECTORES CORRESPONDIENTES DE LOS CONCIERTOS DE LA GIRA WE'RE F'N BACK!
# DE GUNS N' ROSES, CON LA POSIBILIDAD DE CAMBIAR LOS PRECIOS A CUALQUIER DIVISA
# DEL MUNDO, Y OBTENER UNA COMPARACIÓN GLOBAL DE VALORES; ADEMÁS DE LA OPCIÓN DE OBTENER
# PAQUETES DE VIAJES HACIA LOS LUGARES DE LOS EVENTOS.


#IMPORTACIONES
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd
import matplotlib.pyplot as plt
import time



#CONSTANTES, OBTENIDAS CON WEB SCRAPING (WS)

direccion_capeta_raiz_del_programa = 'C:/Users/isaac/Desktop/0-L-9-GRUPO-2-CODIGO-ENTREGA-5'


direccion_carpeta_con_textos = direccion_capeta_raiz_del_programa + '/WEBS GNR Textos/'
patch_web_driver = direccion_capeta_raiz_del_programa + '/chromedriver'

#CHILE
urlchile = open( direccion_carpeta_con_textos
                + 'CHILE Guns N Roses en el Estadio Nacional.txt','r',
                errors='ignore'
                ).read()
sopachile = BeautifulSoup(urlchile, 'html.parser')
#Nombre Sectores CHILE
lugar_ticket_chile = sopachile.find_all('strong', class_='place-name')
lugares_finales_chile = list()
#formato De Título, y correjí algunos errores ortográficos
for i in lugar_ticket_chile:
    lugares_finales_chile.append(i.text.replace('LERÃ','LERI')
                                .replace('Ã‘','Ñ').title()
                                )
#Valores tickets CHILE
valor_ticket_chile = sopachile.find_all('td', class_='text-center off')
valores_tickets_chile = list()
for i in valor_ticket_chile:
    valores_tickets_chile.append(i.text[1:9]) 
#este proceso elimina los valores previos al valor final en la lista
valores_finales_chile   = list() 
a = 2
while a < len(valores_tickets_chile):
    valores_finales_chile.append(valores_tickets_chile[a].replace(',', '.'))
    a += 5
#Salida de datos del WS, tabla CHILE
TABLACHILE1 = pd.DataFrame({'Sector: ': lugares_finales_chile,
                            'Valor: ': valores_finales_chile ,
                            'Moneda: ': 'CLP'}
                            )






#ARGENTINA
urlargentina = open( direccion_carpeta_con_textos
                    + 'ARGENTINA GUNS N’ ROSES en Argentina 2022.text','r',
                    errors='ignore'
                    ).read()
sopaargentina = BeautifulSoup(urlargentina, 'html.parser')
#Nombre sectores ARGENTINA
lugar_ticket_argentina = sopaargentina.find_all('h5')
lugares_finales_argentina = list()
for i in lugar_ticket_argentina:
    lugares_finales_argentina.append(i.text)
#Valores tickets ARGENTINA
valor_ticket_argentina = sopaargentina.find_all('p')
valores_tickets_argentina = list()
for i in valor_ticket_argentina:
    valores_tickets_argentina.append(i.text)
#este proceso corrije errores de obtencion de precios para el WS
valores_A_argentina = list()
valores_B_argentina = list()
a = 7
while a < 17:
    valores_A_argentina.append(valores_tickets_argentina[a][8:17]
                                .replace(',', 'A').replace('.00', '')
                                .replace('A','').replace(' ','')
                                )
    valores_B_argentina.append(valores_tickets_argentina[a][21:30]
                                .replace(',', 'A').replace('.00', '')
                                .replace('A','').replace(' ','')
                                .replace('\xa0','')
                                )
    a += 1
valores_casifinales_argentina = list()
valores_finales_argentina = list()
a = 0
while a < len(valores_A_argentina):
    #sumo los valores de entrada mas cargos
    valores_casifinales_argentina.append(str(int(valores_A_argentina[a])
                                            + int(valores_B_argentina[a])
                                            ))
    #dejo los precios en el formato utilizado por cuex 999.999,99
    valores_finales_argentina.append(valores_casifinales_argentina[a][:-3]
                                    + '.' + valores_casifinales_argentina[a][-3:]
                                    )
    a += 1
#Salida de datos del WS, tabla ARGENTINA
TABLAARGENTINA = pd.DataFrame({'Sector: ': lugares_finales_argentina,
                                'Valor: ': valores_finales_argentina,
                                'Moneda: ': 'ARS'}
                                )






#URUGUAY, se agregan manualmente los precios
lugares_finales_uruguay = [
    'Golden Vip','Campo Vip','Campo General','Campo 3','Platea Olimpica',
    'Olimpica - Anillo 1','Olimpica - Anillo 2','Olimpica - Anillo 3'
    ]
valores_finales_uruguay = [
    '15.000','8.000','5.000','2.700','3.500','4.000','3.000','2.500'
    ]
#Salida de datos del WS, tabla URUGUAY
TABLAURUGUAY = pd.DataFrame({'Sector: ': lugares_finales_uruguay,
                            'Valor: ': valores_finales_uruguay,
                            'Moneda: ': 'UYU'}
                            )





#PERÚ
urlperu = open( direccion_carpeta_con_textos
                + 'PERU GUNS N ROSES 2022.text','r', errors='ignore'
                ).read()
sopaperu = BeautifulSoup(urlperu, 'html.parser')
#Nombres sectores PERU
lugar_ticket_peru = sopaperu.find_all('strong', class_='place-name')
lugares_finales_peru = list()
for i in lugar_ticket_peru:
    lugares_finales_peru.append(i.text.title())
#Valores tickets PERU
valor_ticket_peru = sopaperu.find_all('td', class_='text-center')
valores_tickets_peru = list()
for i in valor_ticket_peru:
    valores_tickets_peru.append(i.text[3:]) 
#este proceso elimina los valores previos al valor final en la lista
valores_finales_peru = list()
a = 3
while a < len(valores_tickets_peru):
    #proceso que corrije errores del formato de str
    valores_finales_peru.append(valores_tickets_peru[a].replace('.00','')
                                .replace('163','1.63')
                                )
    a += 5
#Salida de datos del WS, tabla PERÚ
TABLAPERU1 = pd.DataFrame({'Sector: ': lugares_finales_peru,
                            'Valor :': valores_finales_peru,
                            'Moneda: ': 'PEN'}
                            )






#COLOMBIA
urlcolombia = open( direccion_carpeta_con_textos
                    + 'COLOMBIA GUNS N ROSES.txt','r', errors='ignore'
                    ).read()
sopacolombia = BeautifulSoup(urlcolombia, 'html.parser')
#Obtencion nombre y valores COLOMBIA
lugar_ticket_precio_colombia = sopacolombia.find_all('span', style='color:black')
lugares_tickets_y_valores_colombia = list()
for i in lugar_ticket_precio_colombia:
    lugares_tickets_y_valores_colombia.append(i.text)
#Sectores tickets
lugares_finales_colombia = list()
a = 53
while a < len(lugares_tickets_y_valores_colombia):
    lugares_finales_colombia.append(lugares_tickets_y_valores_colombia[a].title())
    a += 5
#Valores tickets COLOMBIA
valores_finales_colombia = list()
a = 57
while a < len(lugares_tickets_y_valores_colombia):
    valores_finales_colombia.append(lugares_tickets_y_valores_colombia[a][1:])
    a += 5
#Salida de datos del WS, tabla COLOMBIA
TABLACOLOMBIA1 = pd.DataFrame({'Sector: ': lugares_finales_colombia,
                                'Valor :': valores_finales_colombia,
                                'Moneda: ': 'COP'}
                                )






#MÉXICO - MÉRIDA
urlmexico1 = open( direccion_carpeta_con_textos
                    + 'MEXICO MERIDA GUNS N ROSES 2022.text','r',
                    errors='ignore'
                    ).read()
sopamexico1 = BeautifulSoup(urlmexico1, 'html.parser')
#Nombres valores MEX-MERIDA
lugar_ticket_precio_mexico1 = sopamexico1.find_all('option', class_='notranslate')
lugares_tickets_y_valores_mexico1 = list()
for i in lugar_ticket_precio_mexico1:
    lugares_tickets_y_valores_mexico1.append(i.text)
#Nombres sectores MEX-MERIDA
lugares_finales_mexico1 = list()
a = 0
while a < len(lugares_tickets_y_valores_mexico1):
    lugares_finales_mexico1.append(lugares_tickets_y_valores_mexico1[a][49:]
                                    .replace(') - ','').replace('- ','')
                                    )
    a += 1
#Valores tickets MEX-MERIDA
valores_finales_mexico1 = list()
a = 0
while a < len(lugares_tickets_y_valores_mexico1):
    #cambio de elementos del str para que los lea la pagina cuex.com
    valores_finales_mexico1.append(lugares_tickets_y_valores_mexico1[a][1:10]
                                    .replace('.', ',').replace(',', '.')
                                    .replace(' ','').replace('.00','')
                                    )
    a += 1
#Salida de datos del WS, tabla MEX-MERIDA
TABLAMEXICO1 = pd.DataFrame({'Sector: ': lugares_finales_mexico1,
                            'Valor :': valores_finales_mexico1,
                            'Moneda: ': 'MXN'}
                            )






#MÉXICO - Monterrey
urlmexico2 = open( direccion_carpeta_con_textos
                    + 'MEXICO MONTEREY GUNS N ROSES ARE F N BACK.text','r',
                    errors='ignore'
                    ).read()
sopamexico2 = BeautifulSoup(urlmexico2, 'html.parser')
#Nombres sectores MEX-Monterrey
lugar_ticket_mexico2 = sopamexico2.find_all('div', class_='detalleLeyendaMovil')
lugares_finales_mexico2 = list()
for i in lugar_ticket_mexico2:
    lugares_finales_mexico2.append(i.text)
lugares_finales_mexico2.remove('')
#Valores tickets MEX-Monterrey
valor_ticket_mexico2 = sopamexico2.find_all('div', class_='web-contado',
                                            style='padding-left: 3px;'
                                            )
valores_tickets_mexico2 = list()
for i in valor_ticket_mexico2:
    valores_tickets_mexico2.append(i.text)
valores_tickets_A_mexico2 = list()
valores_tickets_B_mexico2 = list()
a = 1
while a < len(valores_tickets_mexico2):
    valores_tickets_A_mexico2.append(int(valores_tickets_mexico2[a][1:7]
                                    .replace('+','').replace(',',''))
                                    )
    valores_tickets_B_mexico2.append(int(valores_tickets_mexico2[a][9:15]
                                    .replace(' Co','').replace('$','')
                                    .replace(',',''))
                                    )
    a += 1
valores_casifinales_mexico2 = list()
valores_finales_mexico2 = list()
a = 0
while a < len(valores_tickets_A_mexico2):
    valores_casifinales_mexico2.append(str(valores_tickets_A_mexico2[a] +
                                            valores_tickets_B_mexico2[a])
                                            )
    valores_finales_mexico2.append(valores_casifinales_mexico2[a][:-3] +
                                    '.' + valores_casifinales_mexico2[a][-3:]
                                    )
    a += 1
#Salida de datos del WS, tabla MEX-Monterrey
TABLAMEXICO2 = pd.DataFrame({'Sector: ': lugares_finales_mexico2,
                            'Valor: ': valores_finales_mexico2,
                            'Moneda: ': 'MXN'}
                            )





#BRASIL SAO PAULO
urlbrasil = open( direccion_carpeta_con_textos
                    + 'BRASIL SAO Guns N Roses.text','r', errors='ignore'
                    ).read()
sopabrasil = BeautifulSoup(urlbrasil, 'html.parser')
#Nombres sectores BRASIL
lugar_ticket_brasil = sopabrasil.find_all('th', scope='row')
lugares_tickets_brasil = list()
for i in lugar_ticket_brasil:
    lugares_tickets_brasil.append(i.text)
lugares_finales_brasil = list()
a = 2
while a < 6 :
    lugares_finales_brasil.append(lugares_tickets_brasil[a])
    a += 1
#Valores tickets BRASIL
valor_ticket_brasil = sopabrasil.find_all('td')
valores_tickets_brasil = list()
for i in valor_ticket_brasil:
    valores_tickets_brasil.append(i.text)
valores_finales_brasil = list()
a = 2
while a < 10:
    valores_finales_brasil.append(valores_tickets_brasil[a][-6:]
                                    .replace(',00','')
                                    )
    a += 2
#Salida de datos del WS, tabla BRASIL
TABLABRASIL = pd.DataFrame({'Sector: ': lugares_finales_brasil,
                            'Valor: ': valores_finales_brasil,
                            'Moneda: ': 'BRL'}
                            )






#JAPON
urljapon = open( direccion_carpeta_con_textos
                + 'JAPON GUNS N ROSES  JAPAN TOUR 2022.text','r',
                errors='ignore'
                ).read()
sopajapon = BeautifulSoup(urljapon, 'html.parser')
#Valores tickets JAPON
valor_ticket_japon = sopajapon.find_all('dd')
valores_tickets_japon = list()
for i in valor_ticket_japon:
    valores_tickets_japon.append(i.text.replace(',','.'))
valores_finales_japon = list()
a = 0
while a < 5:
    valores_finales_japon.append(valores_tickets_japon[a][3:9]
                                )
    a += 1
#Nombres sectores JAPON, los caracteres originales arrojan error en la tabla
lugares_finales_japon = [
    'GOLD Asiento Reservado','SS Asiento','A asiento',
    'SS Asiento Reservado','S Asiento Reservado'
    ]
#Salida de datos del WS, tabla JAPON
TABLAJAPON = pd.DataFrame({'Sector: ': lugares_finales_japon,
                            'Valor: ': valores_finales_japon,
                            'Moneda: ': 'JPY'}
                            )






#AUSTRALIA - MELBOURNE
urlaustralia1 = open( direccion_carpeta_con_textos
                        + 'AUSTRALIA MELBOURNE Guns N Roses NEW M'
                        + 'elbourne 03 Dec 2022.text','r', errors='ignore'
                        ).read()
sopaaustralia1 = BeautifulSoup(urlaustralia1, 'html.parser')
#Nombres sectores AUS-MEL
lugar_ticket_australia1 = sopaaustralia1.find_all(
    'div', class_='radio-checkbox-text section'
    )
lugares_finales_australia1 = list()
for i in lugar_ticket_australia1:
    lugares_finales_australia1.append(i.text[:-7])
#Valores tickets AUS-MEL
valor_ticket_australia1 = sopaaustralia1.find_all('span', class_='price')
valores_finales_australia1 = list()
a = 0
while a < 29:
    valores_finales_australia1.append(str(valor_ticket_australia1[a])[21:-7]
                                            .replace('.00','')
                                            )
    a += 1
#Salida de datos del WS, tabla AUS-MEL
TABLAAUSTRALIA1 = pd.DataFrame({'Sector: ': lugares_finales_australia1,
                                'Valor :': valores_finales_australia1,
                                'Moneda: ': 'AUD'}
                                )






#AUSTRALIA - GOLD COAST
urlaustralia2 = open( direccion_carpeta_con_textos
                        + 'AUSTRALIA Gold Coast Guns N Roses NEW Gold Coast'
                        + ' 24 Nov 2022 Tickets.text','r', errors='ignore'
                        ).read()
sopaaustralia2 = BeautifulSoup(urlaustralia2, 'html.parser')
#Nombres sectores AUS-GOLD
lugar_ticket_australia2 = sopaaustralia2.find_all(
    'div', class_='radio-checkbox-text section'
    )
lugares_finales_australia2 = list()
for i in lugar_ticket_australia2:
    lugares_finales_australia2.append(i.text[:-7])
#Valores tickets AUS-GOLD
valor_ticket_australia2 = sopaaustralia2.find_all('span', class_='price')
valores_finales_australia2 = list()
a = 0
while a < 16:
    valores_finales_australia2.append(str(valor_ticket_australia2[a])[21:-7]
                                            .replace('.00','')
                                            )
    a += 1
#Salida de datos del WS, tabla AUS-GOLD
TABLAAUSTRALIA2 = pd.DataFrame({'Sector: ': lugares_finales_australia2,
                                'Valor :': valores_finales_australia2,
                                'Moneda: ': 'AUD'}
                                )






#AUSTRALIA - PERTH
urlaustralia3 = open( direccion_carpeta_con_textos
                        + 'AUSTRALIA MELBOURNE Guns N Roses NEW Melbourne'
                        + ' 03 Dec 2022.text','r', errors='ignore'
                        ).read()
sopaaustralia3 = BeautifulSoup(urlaustralia3, 'html.parser')
#Nombres sectores AUS-PER
lugar_ticket_australia3 = sopaaustralia3.find_all(
    'div', class_='radio-checkbox-text section'
    )
lugares_finales_australia3 = list()
for i in lugar_ticket_australia3:
    lugares_finales_australia3.append(i.text[:-7])
#Valores tickets AUS-PER
valor_ticket_australia3 = sopaaustralia3.find_all('span', class_='price')
valores_finales_australia3 = list()
a = 0
while a < 29:
    valores_finales_australia3.append(str(valor_ticket_australia3[a])[21:-7]
                                            .replace('.00','')
                                            )
    a += 1
#Salida de datos del WS, tabla AUS-PER
TABLAAUSTRALIA3 = pd.DataFrame({'Sector: ': lugares_finales_australia3,
                                'Valor :': valores_finales_australia3,
                                'Moneda: ': 'AUD'}
                                )






#NUEVA ZELANDA - WELLINGTON
urlnewzealand1 = open( direccion_carpeta_con_textos
                        + 'NUEVA ZELANDA Wellington Guns N Roses NEW Welli'
                        + 'ngton (NZ) 08 Dec 2022 Tickets.text','r',
                        errors='ignore'
                        ).read()
sopanewzealand1 = BeautifulSoup(urlnewzealand1, 'html.parser')
#Nombres sectores NZ-WEL
lugar_ticket_newzealand1 = sopanewzealand1.find_all(
    'div', class_='radio-checkbox-text section'
    )
lugares_finales_newzealand1 = list()
for i in lugar_ticket_newzealand1:
    lugares_finales_newzealand1.append(i.text[:-7])
#Valores tickets NZ-WEL
valor_ticket_newzealand1 = sopanewzealand1.find_all('span', class_='price')
valores_finales_newzealand1 = list()
a = 0
while a < 15:
    valores_finales_newzealand1.append(str(valor_ticket_newzealand1[a])[21:-7]
                                            .replace('.00','')
                                            )
    a += 1
#Salida de datos del WS, tabla NZ-WEL
TABLANUEVAZELANDA1 = pd.DataFrame({'Sector: ': lugares_finales_newzealand1,
                                'Valor :': valores_finales_newzealand1,
                                'Moneda: ': 'NZD'}
                                )







#NUEVA ZELANDA - AUSCKLAND
urlnewzealand2 = open( direccion_carpeta_con_textos
                        + 'NUEVA ZELANDA Auckland Guns N Roses NEW Auckland'
                        + ' (NZ) 10 Dec 2022 Tickets.text','r',
                        errors='ignore'
                        ).read()
sopanewzealand2 = BeautifulSoup(urlnewzealand2, 'html.parser')
#Nombres sectores NZ- AUSC
lugar_ticket_newzealand2 = sopanewzealand2.find_all(
    'div', class_='radio-checkbox-text section'
    )
lugares_finales_newzealand2 = list()
for i in lugar_ticket_newzealand2:
    lugares_finales_newzealand2.append(i.text[:-7])
#Valores tickets NZ-AUSC
valor_ticket_newzealand2 = sopanewzealand2.find_all('span', class_='price')
valores_finales_newzealand2 = list()
a = 0
while a < 11:
    valores_finales_newzealand2.append(str(valor_ticket_newzealand2[a])[21:-7]
                                            .replace('.00','')
                                            )
    a += 1
#Salida de datos del WS, tabla NZ-AUSC
TABLANUEVAZELANDA2 = pd.DataFrame({'Sector: ': lugares_finales_newzealand2,
                                    'Valor :': valores_finales_newzealand2,
                                    'Moneda: ': 'NZD'}
                                    )






#SINGAPUR
urlsingapore = open( direccion_carpeta_con_textos
                    + 'SINGAPORE GUNS N ROSES _ Singapore Sports Hub _ S'
                    + 'ports Entertainment Lifestyle.text','r',
                    errors='ignore'
                    ).read()
sopasingapore = BeautifulSoup(urlsingapore, 'html.parser')
#btencion de datos lugares y valores SINGAPUR
lugar_valor_singapore = sopasingapore.find_all('td')
lugares_valores_singapore = list()
for i in lugar_valor_singapore:
    lugares_valores_singapore.append(i.text)
#Nombre sectores SINGAPUR
lugares_finales_singapore = list()
a = 0
while a < len(lugares_valores_singapore):
    lugares_finales_singapore.append(lugares_valores_singapore[a])
    a += 2
#Valor tickets SINGAPUR
valores_finales_singapore = list()
a = 1
while a < len(lugares_valores_singapore):
    valores_finales_singapore.append(lugares_valores_singapore[a][2:]
                                        .replace(',','.')
                                        )
    a += 2
#Salida de datos del WS, tabla SINGAPUR
TABLASINGAPURE = pd.DataFrame({'Sector: ': lugares_finales_singapore,
                                'Valor :': valores_finales_singapore,
                                'Moneda: ': 'SGD'}
                                )






#TAILANDIA
urltailandia = open( direccion_carpeta_con_textos
                    + 'TAILANDIA Guns N Roses Concert 2022 (Bangkok, Tha'
                    + 'iland).text','r', errors='ignore'
                    ).read()
sopatailandia = BeautifulSoup(urltailandia, 'html.parser')
#Obtencion de datos de lugares y precios TAILANDIA
lugar_valor_tailandia = sopatailandia.find_all('li')
lugares_valores_tailandia = list()
for i in lugar_valor_tailandia:
    lugares_valores_tailandia.append(i.text)
#Nombre sectores TAILANDIA
lugares_finales_tailandia = list()
a = 27
while a < 33:
    lugares_finales_tailandia.append(lugares_valores_tailandia[a][:-14])
    a += 1
#Valores tickets TAILANDIA
valores_finales_tailandia = list()
a = 27
while a < 33:
    valores_finales_tailandia.append(lugares_valores_tailandia[a][-5:]
                                    .replace(',','.')
                                    )
    a += 1
#Salida de datos del WS, tabla TAILANDIA
TABLATAILANDIA = pd.DataFrame({'Sector: ': lugares_finales_tailandia,
                                'Valor :': valores_finales_tailandia,
                                'Moneda: ': 'THB'}
                                )







#FUNCIONES

#proceso de WS con Selenium
def cambio_moneda(pag_cuex_con_mon_ori,preciosanteriores):
    ''' Función que determina el cambio valores de divisa monetaria
     a otra ingresada en el proceso.
    Entradas: url de la pag web con la divisa original (str) y valores
     de moneda a cambiar (lista con flotantes),
    además la función solicita el país de la moneda a cambiar (str)
    Salidas: lista con valores de divisa cambiados a la moneda seleecionada
    '''
    monedadepaiscambiar = input('Ingrese el nombre del pais a cambiar de moneda: ')
    print('\nIgnore los siguientes datos del proceso\n\n--------------------'
            + '-------------------------------------------------------\n'
            )
    driver = webdriver.Chrome(patch_web_driver)
    #inicializamos el navegador
    driver.get(pag_cuex_con_mon_ori)
    time.sleep(7)
    #selecionar pestaña a cambiar moneda
    WebDriverWait(driver, 5)\
        .until(EC.element_to_be_clickable(driver.find_element(
            By.XPATH,'/html/body/cx-root/div/div/div/div[1]/cx-converter/cx-calcul'
            + 'ator/div[1]/div/cx-calculator-form/form/div/div[4]/div/cx-picker/div'))
            ).click()
    #seleccionar pais para cambiar a la moneda
    WebDriverWait(driver, 5)\
        .until(EC.element_to_be_clickable(driver.find_element(
            By.XPATH,'//input[@placeholder="Buscar por moneda o país..."]'))
            ).send_keys(monedadepaiscambiar + Keys.ENTER)
    #obtener valores cambiados
    precioscambiados = list()
    for i in preciosanteriores:
        cadauno_valor = driver.find_element(
            By.XPATH, '/html/body/cx-root/div/div/div/div[1]/cx-converter/cx'
            + '-calculator/div[1]/div/cx-calculator-form/form/div/div[1]/div/c'
            + 'x-amount/input'
            )
        time.sleep(0.5)
        cadauno_valor.send_keys(Keys.BACKSPACE*8 + i + Keys.ENTER)
        precioscadauno = driver.find_element(
            By.CLASS_NAME, 'btn.btn-default.dropdown-toggle.exchange-dropdow'
            + 'n.exchange-to-noborder.notranslate'
            )
        precioscambiados.append(precioscadauno.text[4:])
    nombrecortomone = driver.find_element(
        By.XPATH, '/html/body/cx-root/div/div/div/div[1]/cx-converter/cx-cal'
        + 'culator/div[1]/div/cx-calculator-form/form/div/div[4]/div/cx-picker'
        + '/div/div/div[1]/span[2]'
        )
    nombrecortomonedanueva = list()
    nombrecortomonedanueva.append(nombrecortomone.text)
    driver.close()

    return precioscambiados, nombrecortomonedanueva




def ordenar_precios(listapreciosori):
    '''Funcion que ordena crecientemente los valores de las listas de
    precios de los conciertos
    Entrada: lista de precios de las entradas de un concierto, cada elemento en str
    Salida: lista con los precios ordenados crecientemente de las entradas
    '''
    precioscambio = list()
    for i in listapreciosori:
        i = i.strip()
        if ',' in i:
            aux = float(i.replace(',', '').strip())
        elif '.' in i:
            aux = float(i.replace('.','').strip())
        elif i == '':
            aux = 0
        else:
            aux = float(i.strip())
        precioscambio.append(aux)
    precioscambio.sort()
    precioscambiados = list()
    for i in precioscambio:
        precioscambiados.append(str(i).replace('.',','))
        
    return precioscambiados




#proceso de WS de selenium para la comparación global
def cambiomone_max_min_valor(pag_cuex_con_mon_ori,precioantes,monedadepaiscambiar):
    '''Funcion que realiza el web scraping para obtener un precio en
     una divisa ingresada previamente
    Entradas: paguina cuex con la moneda original (str), lista con un
     valor para cambiar (un elemento) y el pais de la moneda de cambio (str)
    Salida: valor cambiado a la divisa ingresada (str)
    '''
    #el siguiente proceso oculta el navegador
    options = Options()
    options.headless = True
    driver = webdriver.Chrome(patch_web_driver,chrome_options=options)
    #inizializamos el navegador ocultamente
    driver.get(pag_cuex_con_mon_ori)
    time.sleep(5)
    #selecionar pestana para cambiar moneda
    WebDriverWait(driver, 5)\
        .until(EC.element_to_be_clickable(driver.find_element(
            By.XPATH,'/html/body/cx-root/div/div/div/div[1]/cx-converter/cx-calcul'
            + 'ator/div[1]/div/cx-calculator-form/form/div/div[4]/div/cx-picker/div'))
            ).click()
    #seleccionar pais para cambiar a la moneda
    WebDriverWait(driver, 5)\
        .until(EC.element_to_be_clickable(driver.find_element(
            By.XPATH,'//input[@placeholder="Buscar por moneda o país..."]'))
            ).send_keys(monedadepaiscambiar + Keys.ENTER)
    #ingresar pais nuevo y obtener valor cambiado
    cadauno_valor = driver.find_element(
        By.XPATH, '/html/body/cx-root/div/div/div/div[1]/cx-converter/cx-calcul'
        + 'ator/div[1]/div/cx-calculator-form/form/div/div[1]/div/cx-amount/input'
        )
    time.sleep(0.5)
    cadauno_valor.send_keys(Keys.BACKSPACE*8 + precioantes + Keys.ENTER)
    precioscadauno = driver.find_element(
        By.CLASS_NAME, 'btn.btn-default.dropdown-toggle.exchange-dropdown.excha'
        + 'nge-to-noborder.notranslate'
        )
    precioscambiados = precioscadauno.text[4:]
    driver.close()

    return precioscambiados




#proceso de WS de Selenium
def nombrecorto_monedanueva(pag_cuex_con_mon_ori,monedadepaiscambiar):
    '''Funcion que realiza el web scraping para obtener la abreviacion
     de la divisa ingresada previamente
    Entradas: paguina cuex con la moneda original (str), lista con un
     valor para cambiar (un elemento) y el pais de la moneda de cambio (str)
    Salida: lista con la abreviacion del nombre de la moneda en str
    '''
    #el siguiente proceso oculta el navegador
    options = Options()
    options.headless = True
    driver = webdriver.Chrome(patch_web_driver,chrome_options=options)
    #iniciamos el navegador ocultamente
    driver.get(pag_cuex_con_mon_ori)
    time.sleep(5)
   #selecionar pestana para cambiar moneda
    WebDriverWait(driver, 5)\
        .until(EC.element_to_be_clickable(driver.find_element(
            By.XPATH,'/html/body/cx-root/div/div/div/div[1]/cx-converter/cx-calcul'
            + 'ator/div[1]/div/cx-calculator-form/form/div/div[4]/div/cx-picker/div'))
            ).click()
    #seleccionar pais para cambiar a la moneda
    WebDriverWait(driver, 5)\
        .until(EC.element_to_be_clickable(driver.find_element(
            By.XPATH,'//input[@placeholder="Buscar por moneda o país..."]'))
            ).send_keys(monedadepaiscambiar + Keys.ENTER)
    #nombre moneda abreviado
    time.sleep(0.5)
    nombrecortomone = driver.find_element(
        By.XPATH, '/html/body/cx-root/div/div/div/div[1]/cx-converter/cx-calcu'
        + 'lator/div[1]/div/cx-calculator-form/form/div/div[4]/div/cx-picker/div'
        + '/div/div[1]/span[2]'
        )
    nombrecortomonedanueva = list()
    nombrecortomonedanueva.append(nombrecortomone.text)
    driver.close()

    return nombrecortomonedanueva




#proceso de WS de Selenium, paquetes de viaje pagina cocha.com
def precios_paquetes_de_viajes(pais_de_destino):
    ''' Funcion que realiza web scraping para obtener paquetes de viajes con sus
    datos asociados
    Entrada: Str con el nombre del lugar de destino
    Salida: 5 listas con strings de elementos con nombre de hoteles, direeciones, 
    precios de paquetes, dias de viaje, paises abreviados
    '''
    print('A continuación se abrirá el navegador, usted deberá esperar ' +
        'el apartado de fecha de viaje, \ndonde debe seleccionar solamente ' +
        'el día de ida y de regreso. No debe hacer click sobre la\n' +
        'opción "listo"\n'
        )
    ciudad_origen = input('Por favor, ingrese la ciudad de origen seguido del pais: ')
    print('\nIgnore los siguientes datos del proceso\n\n--------------------'
            + '-------------------------------------------------------\n'
            )

    url = 'https://www.cocha.com/paquetes'
    driver = webdriver.Chrome(patch_web_driver)
    driver.get(url)
    driver.set_window_size(600, 700)
    time.sleep(2)

    #seleccionar pestaña de lugar de origen e ingresarlo
    seleccionarpestañalugaroriginal = driver.find_element(By.CSS_SELECTOR, 'div.mat-form-field-infix.ng-tns-c78-2')
    time.sleep(1)
    seleccionarpestañalugaroriginal.click()
    seleccionarpestlugaroriginal = driver.find_element(By.CSS_SELECTOR, 'div.mat-form-field-flex.ng-tns-c78-26')
    time.sleep(1)
    seleccionarpestlugaroriginal.click()
    ingresarlugaroriginal = driver.find_element(By.XPATH, '//*[@id="auto_complete_originModal"]')
    ingresarlugaroriginal.send_keys(Keys.BACKSPACE*8 + ciudad_origen)
    time.sleep(4)
    seleccionarlugaroriginal = driver.find_element(By.CSS_SELECTOR, 'div.option.separate.first.ng-star-inserted')
    seleccionarlugaroriginal.click()
    time.sleep(2)

    #seleccionar pestaña lugar de llegada e ingresarlo
    seleecionarpestañadiaida = driver.find_element(By.CSS_SELECTOR, 'div.mat-form-field-infix.ng-tns-c78-1')
    seleecionarpestañadiaida.click()
    seleccionarpestlugarllegada = driver.find_element(By.CSS_SELECTOR, 'div.mat-form-field-infix.ng-tns-c78-27')
    time.sleep(1)
    seleccionarpestlugarllegada.click()
    ingresarlugarllegada = driver.find_element(By.XPATH, '//*[@id="auto_complete_destinationModal"]')
    ingresarlugarllegada.send_keys(Keys.BACKSPACE*8 + pais_de_destino)
    time.sleep(4)
    seleccionarlugarllegada = driver.find_element(By.CSS_SELECTOR, 'div.option.separate.last.first.ng-star-inserted')
    seleccionarlugarllegada.click()
    time.sleep(3)

    #seleccionar dia de ida (cambia dependiendo del dia de ejecución)
    seleccionarpestañadiaida = driver.find_element(By.XPATH, '/html/body/app-root/app-viajes/div[1]/div[2]/div/cx-searchbox/div/div[2]/div[1]/cx-searchbox-inputs/div/div[2]/cx-cocha-calendar/div/div[1]')
    seleccionarpestañadiaida.click()
    time.sleep(30)

    #en este momento el usurio selecciona los dias de ida y de llegada, NO seleeciona la opción listo
    seleccionaraplicardias = driver.find_element(By.CSS_SELECTOR, 'button.mat-focus-indicator.h-45.w-100.mat-raised-button.mat-button-base.mat-primary')
    seleccionaraplicardias.click()
    time.sleep(1)

    #iniciar busqueda
    seleccionarbuscar = driver.find_element(By.CSS_SELECTOR, 'button.mat-focus-indicator.mat-raised-button.mat-button-base.mat-primary.h-45.w-90')
    seleccionarbuscar.click()
    time.sleep(4)

    #cambiamos a la nueva pestaña que se abre
    driver.switch_to.window(driver.window_handles[1])
    time.sleep(20)

    #Obtener nombre hotel de los primeros 3 paquetes
    obtenernombrehotel = driver.find_elements(By.TAG_NAME, 'h2')
    nombreshoteles = list()
    for i in obtenernombrehotel:
        nombreshoteles.append(i.text)
    nombres_hoteles_finales = list()
    a = 0
    while a < 3:
        nombres_hoteles_finales.append(nombreshoteles[a])
        a += 1

    #Obtener dias del paquete de viaje
    obtenerdiasdeviaje = driver.find_elements(By.TAG_NAME, 'span')
    diasdeviajepaquetes = list()
    for i in obtenerdiasdeviaje:
        diasdeviajepaquetes.append(i.text)
    diasdeviaje = list()
    a = 25
    while a < 27:
        diasdeviaje.append(diasdeviajepaquetes[a])
        a += 1
    dias_viaje_finales = diasdeviaje[0] + diasdeviaje[1]

    #Obtener precios de los 3 primeros paquetes
    obtenerpreciospaquetes = driver.find_elements(By.CLASS_NAME, 'now')
    preciostodospaquetes = list()
    for i in obtenerpreciospaquetes:
        preciostodospaquetes.append(i.text)
    precios_paquetes_finales = list()
    a = 0
    while a < 3:
        precios_paquetes_finales.append(preciostodospaquetes[a][1:].replace('.',''))
        a += 1

    #Obtener abreviacion paises de viajes
    paises_abreviacion_viajes = diasdeviajepaquetes[23] + ' ' + diasdeviajepaquetes[24]

    #Obtener direcciones hoteles
    obtenerdirecciones = driver.find_elements(By.CLASS_NAME, 'text')
    direcciones_varias = list()
    for i in obtenerdirecciones:
        direcciones_varias.append(i.text)
    direcciones_finales = list()
    a = 6
    while a < 9:
        direcciones_finales.append(direcciones_varias[a] + ',' + diasdeviajepaquetes[24][1:])
        a += 1

    driver.close()
    driver.switch_to.window(driver.window_handles[0])
    driver.close()

    print('\n---------------------------------------------------------------------------\n')

    return nombres_hoteles_finales, direcciones_finales, precios_paquetes_finales, dias_viaje_finales, paises_abreviacion_viajes







#PROCESO, Inicio programa
print('\n\n')
print(
    'Bienvenido al programa de obtención, comparación y conversión de precios ' +
    'de las entradas para los conciertos de la gira de Guns N Roses\n'
    )
print(
    'Menú Principal, opciones para elegir \n  1.- Precios Chile \n' +
    '  2.- Precios Argentina \n  3.- Precios Uruguay \n  4.- Precios Perú \n' +
    '  5.- Precios Colombia \n  6.- Precios México - Mérida \n' +
    '  7.- Precios México - Monterrey \n  8.- Precios Brasil \n' +
    '  9.- Precios Japón \n  10.- Precios Australia - Melbourne  \n' +
    '  11.- Precios Australia - Gold Coast \n  12.- Precios Australia - Perth \n' +
    '  13.- Precios Nueva Zelanda - Wellington \n  14.- Precios Nueva Zelanda - Auckland \n' +
    '  15.- Precios Singapur \n  16.- Precios Tailandia \n  17.- Comparación Global \n' +
    '  18.- Salir'
    )

entrada = 'a'



while entrada != '18':

    entrada = input('Por favor, ingrese la opción que le parezca conveniente: ')
    print('\n---------------------------------------------------------------------------\n')

    if entrada == '1':

        print('')
        print('Guns N Roses en Chile - Santiago, Estadio Nacional de Chile, 5 de Octubre')
        print(TABLACHILE1)
        subentrada = 'a'


        while subentrada != '3':

            print('\n---------------------------------------------------------------------------\n')
            subentrada = input(
                '\nSubmenú, opciones para elegir\n' +
                '  1.- Obtener valores de entradas en otra divisa \n' +
                '  2.- Obtener paquetes de viajes hacia Chile - Santiago \n' +
                '  3.- Volver al Menú Principal\nPor favor, ingrese la opción que le parezca conveniente: '
                )
            print('\n---------------------------------------------------------------------------\n')


            if subentrada == '1':
                preciosconvertidosCH, nombrecortonuevamoneda = cambio_moneda(
                    'https://cuex.com/es/clp-usd',valores_finales_chile
                    )
                tabla = pd.DataFrame({'Sector: ': lugares_finales_chile,
                                        'Valor: ': preciosconvertidosCH,
                                        'Moneda: ': nombrecortonuevamoneda[0]}
                                        )
                print('\n---------------------------------------------------------------------------\n')
                print('Guns N Roses en Chile - Santiago, Estadio Nacional de Chile, 5 de Octubre 2022')
                print(tabla)
                print('')


            elif subentrada == '2':
                nombre_hoteles, direcciones_hoteles, precios_paquetes, dias_viaje, paises_abre = precios_paquetes_de_viajes('Santiago Chile')
                precios_paquetes_finales, nombrecortonuevamoneda = cambio_moneda('https://cuex.com/es/clp-usd',precios_paquetes)

                print('\n---------------------------------------------------------------------------\n')
                print('Precios de paquetes de viajes hacia Santiago Chile, vuelo y hotel\n')
                a = 0
                while a < 3:
                    print('Nombre del Hotel: ' + nombre_hoteles[a] + ', ' + direcciones_hoteles[a] + '; Lugares: ' + paises_abre)
                    print('Precio: ' + precios_paquetes_finales[a] + ' '+ nombrecortonuevamoneda[0] + ', Por persona')
                    print('\n')
                    a = a + 1



            elif subentrada == '3':
                print('Volviendo al menú principal')
                print('\n---------------------------------------------------------------------------\n')
                #acá se imprime el menú, aunque no se sale del ciclo principal
                print(
                    'Menú Principal, opciones para elegir \n  1.- Precios Chile \n' +
                    '  2.- Precios Argentina \n  3.- Precios Uruguay \n  4.- Precios Perú \n' +
                    '  5.- Precios Colombia \n  6.- Precios México - Mérida \n' +
                    '  7.- Precios México - Monterrey \n  8.- Precios Brasil \n' +
                    '  9.- Precios Japón \n  10.- Precios Australia - Melbourne  \n' +
                    '  11.- Precios Australia - Gold Coast \n  12.- Precios Australia - Perth \n' +
                    '  13.- Precios Nueva Zelanda - Wellington \n  14.- Precios Nueva Zelanda - Auckland \n' +
                    '  15.- Precios Singapur \n  16.- Precios Tailandia \n  17.- Comparación Global \n' +
                    '  18.- Salir'
                    )
            else:
                print('Valor inválido, por favor, vuelva a intentarlo')






    elif entrada == '2':

        print('')
        print('Guns N Roses en Argentina - Buenos Aires, Estadio Monumental River Plate, 30 de Septiembre 2022')
        print(TABLAARGENTINA)
        subentrada = 'a'


        while subentrada != '3':

            print('\n---------------------------------------------------------------------------\n')
            subentrada = input(
                '\nSubmenú, opciones para elegir\n' +
                '  1.- Obtener valores de entradas en otra divisa \n' +
                '  2.- Obtener paquetes de viajes hacia Argentina - Buenos Aires \n' +
                '  3.- Volver al Menú Principal\nPor favor, ingrese la opción que le parezca conveniente: '
                )
            print('\n---------------------------------------------------------------------------\n')


            if subentrada == '1':
                preciosconvertidosAR, nombrecortonuevamoneda = cambio_moneda(
                    'https://cuex.com/es/ars-usd',valores_finales_argentina
                    )
                tabla = pd.DataFrame({'Sector: ': lugares_finales_argentina,
                                        'Valor: ': preciosconvertidosAR,
                                        'Moneda: ': nombrecortonuevamoneda[0]}
                                        )
                print('\n---------------------------------------------------------------------------\n')
                print('Guns N Roses en Argentina - Buenos Aires, Estadio Monumental River Plate, 30 de Septiembre 2022')
                print(tabla)
                print('')


            elif subentrada == '2':
                nombre_hoteles, direcciones_hoteles, precios_paquetes, dias_viaje, paises_abre = precios_paquetes_de_viajes('Buenos Aires Argentina')
                precios_paquetes_finales, nombrecortonuevamoneda = cambio_moneda('https://cuex.com/es/clp-usd',precios_paquetes)        

                print('\n---------------------------------------------------------------------------\n')
                print('Precios de paquetes de viajes hacia Buenos Aires Argentina, vuelo y hotel\n')
                a = 0
                while a < 3:
                    print('Nombre del Hotel: ' + nombre_hoteles[a] + ', ' + direcciones_hoteles[a] + '; Lugares: ' + paises_abre)
                    print('Precio: ' + precios_paquetes_finales[a] + ' '+ nombrecortonuevamoneda[0] + ', Por persona')
                    print('\n')
                    a = a + 1


            elif subentrada == '3':
                print('Volviendo al menú principal')
                print('\n---------------------------------------------------------------------------\n')
                #acá se imprime el menú, aunque no se sale del ciclo principal
                print(
                    'Menú Principal, opciones para elegir \n  1.- Precios Chile \n' +
                    '  2.- Precios Argentina \n  3.- Precios Uruguay \n  4.- Precios Perú \n' +
                    '  5.- Precios Colombia \n  6.- Precios México - Mérida \n' +
                    '  7.- Precios México - Monterrey \n  8.- Precios Brasil \n' +
                    '  9.- Precios Japón \n  10.- Precios Australia - Melbourne  \n' +
                    '  11.- Precios Australia - Gold Coast \n  12.- Precios Australia - Perth \n' +
                    '  13.- Precios Nueva Zelanda - Wellington \n  14.- Precios Nueva Zelanda - Auckland \n' +
                    '  15.- Precios Singapur \n  16.- Precios Tailandia \n  17.- Comparación Global \n' +
                    '  18.- Salir'
                    )
            else:
                print('Valor inválido, por favor, vuelva a intentarlo')






    elif entrada == '3':

        print('')
        print('Guns N Roses en Uruguay - Montevideo, Estadio Centenario, 2 de Octubre 2022')
        print(TABLAURUGUAY)
        subentrada = 'a'


        while subentrada != '3':

            print('\n---------------------------------------------------------------------------\n')
            subentrada = input(
                '\nSubmenú, opciones para elegir\n' +
                '  1.- Obtener valores de entradas en otra divisa \n' +
                '  2.- Obtener paquetes de viajes hacia Uruguay - Montevideo \n' +
                '  3.- Volver al Menú Principal\nPor favor, ingrese la opción que le parezca conveniente: '
                )
            print('\n---------------------------------------------------------------------------\n')


            if subentrada == '1':
                preciosconvertidosURU, nombrecortonuevamoneda = cambio_moneda(
                    'https://cuex.com/es/uyu-usd',valores_finales_uruguay
                    )
                tabla = pd.DataFrame({'Sector: ': lugares_finales_uruguay,
                                        'Valor: ': preciosconvertidosURU,
                                        'Moneda: ': nombrecortonuevamoneda[0]}
                                        )
                print('\n---------------------------------------------------------------------------\n')
                print('Guns N Roses en Uruguay - Montevideo, Estadio Centenario, 2 de Octubre 2022')
                print(tabla)
                print('')


            elif subentrada == '2':
                nombre_hoteles, direcciones_hoteles, precios_paquetes, dias_viaje, paises_abre = precios_paquetes_de_viajes('Montevideo Uruguay')
                precios_paquetes_finales, nombrecortonuevamoneda = cambio_moneda('https://cuex.com/es/clp-usd',precios_paquetes)

                print('\n---------------------------------------------------------------------------\n')
                print('Precios de paquetes de viajes hacia Montevideo Uruguay, vuelo y hotel\n')
                a = 0
                while a < 3:
                    print('Nombre del Hotel: ' + nombre_hoteles[a] + ', ' + direcciones_hoteles[a] + '; Lugares: ' + paises_abre)
                    print('Precio: ' + precios_paquetes_finales[a] + ' '+ nombrecortonuevamoneda[0] + ', Por persona')
                    print('\n')
                    a = a + 1


            elif subentrada == '3':
                print('Volviendo al menú principal')
                print('\n---------------------------------------------------------------------------\n')
                #acá se imprime el menú, aunque no se sale del ciclo principal
                print(
                    'Menú Principal, opciones para elegir \n  1.- Precios Chile \n' +
                    '  2.- Precios Argentina \n  3.- Precios Uruguay \n  4.- Precios Perú \n' +
                    '  5.- Precios Colombia \n  6.- Precios México - Mérida \n' +
                    '  7.- Precios México - Monterrey \n  8.- Precios Brasil \n' +
                    '  9.- Precios Japón \n  10.- Precios Australia - Melbourne  \n' +
                    '  11.- Precios Australia - Gold Coast \n  12.- Precios Australia - Perth \n' +
                    '  13.- Precios Nueva Zelanda - Wellington \n  14.- Precios Nueva Zelanda - Auckland \n' +
                    '  15.- Precios Singapur \n  16.- Precios Tailandia \n  17.- Comparación Global \n' +
                    '  18.- Salir'
                    )
            else:
                print('Valor inválido, por favor, vuelva a intentarlo')






    elif entrada == '4':

        print('')
        print('Guns N Roses en Perú - Lima, Estadio San Marcos, 8 de Octubre 2022')
        print(TABLAPERU1)
        subentrada = 'a'


        while subentrada != '3':

            print('\n---------------------------------------------------------------------------\n')
            subentrada = input(
                '\nSubmenú, opciones para elegir\n' +
                '  1.- Obtener valores de entradas en otra divisa \n' +
                '  2.- Obtener paquetes de viajes hacia Perú - Lima \n' +
                '  3.- Volver al Menú Principal\nPor favor, ingrese la opción que le parezca conveniente: '
                )
            print('\n---------------------------------------------------------------------------\n')


            if subentrada == '1':
                preciosconvertidosPERU, nombrecortonuevamoneda = cambio_moneda(
                    'https://cuex.com/es/pen-usd',valores_finales_peru
                    )
                tabla = pd.DataFrame({'Sector: ': lugares_finales_peru,
                                        'Valor: ': preciosconvertidosPERU,
                                        'Moneda: ': nombrecortonuevamoneda[0]}
                                        )
                print('\n---------------------------------------------------------------------------\n')
                print('Guns N Roses en Perú - Lima, Estadio San Marcos, 8 de Octubre 2022')
                print(tabla)
                print('')


            elif subentrada == '2':
                nombre_hoteles, direcciones_hoteles, precios_paquetes, dias_viaje, paises_abre = precios_paquetes_de_viajes('Lima')
                precios_paquetes_finales, nombrecortonuevamoneda = cambio_moneda('https://cuex.com/es/clp-usd',precios_paquetes)

                print('\n---------------------------------------------------------------------------\n')
                print('Precios de paquetes de viajes hacia Lima Perú, vuelo y hotel\n')
                a = 0
                while a < 3:
                    print('Nombre del Hotel: ' + nombre_hoteles[a] + ', ' + direcciones_hoteles[a] + '; Lugares: ' + paises_abre)
                    print('Precio: ' + precios_paquetes_finales[a] + ' '+ nombrecortonuevamoneda[0] + ', Por persona')
                    print('\n')
                    a = a + 1
                

            elif subentrada == '3':
                print('Volviendo al menú principal')
                print('\n---------------------------------------------------------------------------\n')
                #acá se imprime el menú, aunque no se sale del ciclo principal
                print(
                    'Menú Principal, opciones para elegir \n  1.- Precios Chile \n' +
                    '  2.- Precios Argentina \n  3.- Precios Uruguay \n  4.- Precios Perú \n' +
                    '  5.- Precios Colombia \n  6.- Precios México - Mérida \n' +
                    '  7.- Precios México - Monterrey \n  8.- Precios Brasil \n' +
                    '  9.- Precios Japón \n  10.- Precios Australia - Melbourne  \n' +
                    '  11.- Precios Australia - Gold Coast \n  12.- Precios Australia - Perth \n' +
                    '  13.- Precios Nueva Zelanda - Wellington \n  14.- Precios Nueva Zelanda - Auckland \n' +
                    '  15.- Precios Singapur \n  16.- Precios Tailandia \n  17.- Comparación Global \n' +
                    '  18.- Salir'
                    )
            else:
                print('Valor inválido, por favor, vuelva a intentarlo')



    elif entrada == '5':

        print('')
        print('Guns N Roses en Colombia - Bogotá, Estadio El Campín, 11 de Octubre 2022')
        print(TABLACOLOMBIA1)
        subentrada = 'a'


        while subentrada != '3':

            print('\n---------------------------------------------------------------------------\n')
            subentrada = input(
                '\nSubmenú, opciones para elegir\n' +
                '  1.- Obtener valores de entradas en otra divisa \n' +
                '  2.- Obtener paquetes de viajes hacia Colombia - Bogotá \n' +
                '  3.- Volver al Menú Principal\nPor favor, ingrese la opción que le parezca conveniente: '
                )
            print('\n---------------------------------------------------------------------------\n')


            if subentrada == '1':
                preciosconvertidosCOLOM, nombrecortonuevamoneda = cambio_moneda(
                    'https://cuex.com/es/cop-usd',valores_finales_colombia
                    )
                tabla = pd.DataFrame({'Sector: ': lugares_finales_colombia,
                                        'Valor: ': preciosconvertidosCOLOM,
                                        'Moneda: ': nombrecortonuevamoneda[0]}
                                        )
                print('\n---------------------------------------------------------------------------\n')
                print('Guns N Roses en Colombia - Bogotá, Estadio El Campín, 11 de Octubre 2022')
                print(tabla)
                print('')


            elif subentrada == '2':
                nombre_hoteles, direcciones_hoteles, precios_paquetes, dias_viaje, paises_abre = precios_paquetes_de_viajes('Bogota Colombia')
                precios_paquetes_finales, nombrecortonuevamoneda = cambio_moneda('https://cuex.com/es/clp-usd',precios_paquetes)

                print('\n---------------------------------------------------------------------------\n')
                print('Precios de paquetes de viajes hacia Bogotá Colombia, vuelo y hotel\n')
                a = 0
                while a < 3:
                    print('Nombre del Hotel: ' + nombre_hoteles[a] + ', ' + direcciones_hoteles[a] + '; Lugares: ' + paises_abre)
                    print('Precio: ' + precios_paquetes_finales[a] + ' '+ nombrecortonuevamoneda[0] + ', Por persona')
                    print('\n')
                    a = a + 1


            elif subentrada == '3':
                print('Volviendo al menú principal')
                print('\n---------------------------------------------------------------------------\n')
                #acá se imprime el menú, aunque no se sale del ciclo principal
                print(
                    'Menú Principal, opciones para elegir \n  1.- Precios Chile \n' +
                    '  2.- Precios Argentina \n  3.- Precios Uruguay \n  4.- Precios Perú \n' +
                    '  5.- Precios Colombia \n  6.- Precios México - Mérida \n' +
                    '  7.- Precios México - Monterrey \n  8.- Precios Brasil \n' +
                    '  9.- Precios Japón \n  10.- Precios Australia - Melbourne  \n' +
                    '  11.- Precios Australia - Gold Coast \n  12.- Precios Australia - Perth \n' +
                    '  13.- Precios Nueva Zelanda - Wellington \n  14.- Precios Nueva Zelanda - Auckland \n' +
                    '  15.- Precios Singapur \n  16.- Precios Tailandia \n  17.- Comparación Global \n' +
                    '  18.- Salir'
                    )
            else:
                print('Valor inválido, por favor, vuelva a intentarlo')






    elif entrada == '6':

        print('')
        print('Guns N Roses en México - Mérida, Centro de Espectáculos Xmatkuil, 15 de Octubre 2022')
        print(TABLAMEXICO1)
        subentrada = 'a'


        while subentrada != '3':

            print('\n---------------------------------------------------------------------------\n')
            subentrada = input(
                '\nSubmenú, opciones para elegir\n' +
                '  1.- Obtener valores de entradas en otra divisa \n' +
                '  2.- Obtener paquetes de viajes hacia México - Mérida \n' +
                '  3.- Volver al Menú Principal\nPor favor, ingrese la opción que le parezca conveniente: '
                )
            print('\n---------------------------------------------------------------------------\n')


            if subentrada == '1':
                preciosconvertidosMXMER, nombrecortonuevamoneda = cambio_moneda(
                    'https://cuex.com/es/mxn-usd',valores_finales_mexico1
                    )
                tabla = pd.DataFrame({'Sector: ': lugares_finales_mexico1,
                                        'Valor: ': preciosconvertidosMXMER,
                                        'Moneda: ': nombrecortonuevamoneda[0]}
                                        )
                print('\n---------------------------------------------------------------------------\n')
                print('Guns N Roses en México - Mérida, Centro de Espectáculos Xmatkuil, 15 de Octubre 2022')
                print(tabla)
                print('')


            elif subentrada == '2':
                nombre_hoteles, direcciones_hoteles, precios_paquetes, dias_viaje, paises_abre = precios_paquetes_de_viajes('Tulum Mexico')
                precios_paquetes_finales, nombrecortonuevamoneda = cambio_moneda('https://cuex.com/es/clp-usd',precios_paquetes)

                print('\n---------------------------------------------------------------------------\n')
                print('Precios de paquetes de viajes hacia Tulum México, vuelo y hotel\n')
                a = 0
                while a < 3:
                    print('Nombre del Hotel: ' + nombre_hoteles[a] + ', ' + direcciones_hoteles[a] + '; Lugares: ' + paises_abre)
                    print('Precio: ' + precios_paquetes_finales[a] + ' '+ nombrecortonuevamoneda[0] + ', Por persona')
                    print('\n')
                    a = a + 1


            elif subentrada == '3':
                print('Volviendo al menú principal')
                print('\n---------------------------------------------------------------------------\n')
                #acá se imprime el menú, aunque no se sale del ciclo principal
                print(
                    'Menú Principal, opciones para elegir \n  1.- Precios Chile \n' +
                    '  2.- Precios Argentina \n  3.- Precios Uruguay \n  4.- Precios Perú \n' +
                    '  5.- Precios Colombia \n  6.- Precios México - Mérida \n' +
                    '  7.- Precios México - Monterrey \n  8.- Precios Brasil \n' +
                    '  9.- Precios Japón \n  10.- Precios Australia - Melbourne  \n' +
                    '  11.- Precios Australia - Gold Coast \n  12.- Precios Australia - Perth \n' +
                    '  13.- Precios Nueva Zelanda - Wellington \n  14.- Precios Nueva Zelanda - Auckland \n' +
                    '  15.- Precios Singapur \n  16.- Precios Tailandia \n  17.- Comparación Global \n' +
                    '  18.- Salir'
                    )
            else:
                print('Valor inválido, por favor, vuelva a intentarlo')






    elif entrada == '7':

        print('')
        print('Guns N Roses en México - Monterrey, Estadio Mobil Súper, 23 de Octubre 2022')
        print(TABLAMEXICO2)
        subentrada = 'a'


        while subentrada != '3':

            print('\n---------------------------------------------------------------------------\n')
            subentrada = input(
                '\nSubmenú, opciones para elegir\n' +
                '  1.- Obtener valores de entradas en otra divisa \n' +
                '  2.- Obtener paquetes de viajes hacia México - Monterrey \n' +
                '  3.- Volver al Menú Principal\nPor favor, ingrese la opción que le parezca conveniente: '
                )
            print('\n---------------------------------------------------------------------------\n')


            if subentrada == '1':
                preciosconvertidosMXMONT, nombrecortonuevamoneda = cambio_moneda(
                    'https://cuex.com/es/mxn-usd',valores_finales_mexico2
                    )
                tabla = pd.DataFrame({'Sector: ': lugares_finales_mexico2,
                                        'Valor: ': preciosconvertidosMXMONT,
                                        'Moneda: ': nombrecortonuevamoneda[0]}
                                        )
                print('\n---------------------------------------------------------------------------\n')
                print('Guns N Roses en México - Monterrey, Estadio Mobil Súper, 23 de Octubre 2022')
                print(tabla)
                print('')


            elif subentrada == '2':
                nombre_hoteles, direcciones_hoteles, precios_paquetes, dias_viaje, paises_abre = precios_paquetes_de_viajes('Ciudad de Mexico')
                precios_paquetes_finales, nombrecortonuevamoneda = cambio_moneda('https://cuex.com/es/clp-usd',precios_paquetes)

                print('\n---------------------------------------------------------------------------\n')
                print('Precios de paquetes de viajes hacia Ciudad de México, vuelo y hotel\n')
                a = 0
                while a < 3:
                    print('Nombre del Hotel: ' + nombre_hoteles[a] + ', ' + direcciones_hoteles[a] + '; Lugares: ' + paises_abre)
                    print('Precio: ' + precios_paquetes_finales[a] + ' '+ nombrecortonuevamoneda[0] + ', Por persona')
                    print('\n')
                    a = a + 1


            elif subentrada == '3':
                print('Volviendo al menú principal')
                print('\n---------------------------------------------------------------------------\n')
                #acá se imprime el menú, aunque no se sale del ciclo principal
                print(
                    'Menú Principal, opciones para elegir \n  1.- Precios Chile \n' +
                    '  2.- Precios Argentina \n  3.- Precios Uruguay \n  4.- Precios Perú \n' +
                    '  5.- Precios Colombia \n  6.- Precios México - Mérida \n' +
                    '  7.- Precios México - Monterrey \n  8.- Precios Brasil \n' +
                    '  9.- Precios Japón \n  10.- Precios Australia - Melbourne  \n' +
                    '  11.- Precios Australia - Gold Coast \n  12.- Precios Australia - Perth \n' +
                    '  13.- Precios Nueva Zelanda - Wellington \n  14.- Precios Nueva Zelanda - Auckland \n' +
                    '  15.- Precios Singapur \n  16.- Precios Tailandia \n  17.- Comparación Global \n' +
                    '  18.- Salir'
                    )
            else:
                print('Valor inválido, por favor, vuelva a intentarlo')






    elif entrada == '8':

        print('')
        print('Guns N Roses en Brasil - São Paulo, Estadio Allianz Parque, 24 de Septiembre 2022')
        print(TABLABRASIL)
        subentrada = 'a'


        while subentrada != '3':

            print('\n---------------------------------------------------------------------------\n')
            subentrada = input(
                '\nSubmenú, opciones para elegir\n' +
                '  1.- Obtener valores de entradas en otra divisa \n' +
                '  2.- Obtener paquetes de viajes hacia Brasil - São Paulo \n' +
                '  3.- Volver al Menú Principal\nPor favor, ingrese la opción que le parezca conveniente: '
                )
            print('\n---------------------------------------------------------------------------\n')


            if subentrada == '1':
                preciosconvertidosBR, nombrecortonuevamoneda = cambio_moneda(
                    'https://cuex.com/es/brl-usd',valores_finales_brasil
                    )
                tabla = pd.DataFrame({'Sector: ': lugares_finales_brasil,
                                        'Valor: ': preciosconvertidosBR,
                                        'Moneda: ': nombrecortonuevamoneda[0]}
                                        )
                print('\n---------------------------------------------------------------------------\n')
                print('Guns N Roses en Brasil - São Paulo, Estadio Allianz Parque, 24 de Septiembre 2022')
                print(tabla)
                print('')


            elif subentrada == '2':
                nombre_hoteles, direcciones_hoteles, precios_paquetes, dias_viaje, paises_abre = precios_paquetes_de_viajes('Sao Pablo Brasil')
                precios_paquetes_finales, nombrecortonuevamoneda = cambio_moneda('https://cuex.com/es/clp-usd',precios_paquetes)

                print('\n---------------------------------------------------------------------------\n')
                print('Precios de paquetes de viajes hacia São Paulo Brasil, vuelo y hotel\n')
                a = 0
                while a < 3:
                    print('Nombre del Hotel: ' + nombre_hoteles[a] + ', ' + direcciones_hoteles[a] + '; Lugares: ' + paises_abre)
                    print('Precio: ' + precios_paquetes_finales[a] + ' '+ nombrecortonuevamoneda[0] + ', Por persona')
                    print('\n')
                    a = a + 1


            elif subentrada == '3':
                print('Volviendo al menú principal')
                print('\n---------------------------------------------------------------------------\n')
                #acá se imprime el menú, aunque no se sale del ciclo principal
                print(
                    'Menú Principal, opciones para elegir \n  1.- Precios Chile \n' +
                    '  2.- Precios Argentina \n  3.- Precios Uruguay \n  4.- Precios Perú \n' +
                    '  5.- Precios Colombia \n  6.- Precios México - Mérida \n' +
                    '  7.- Precios México - Monterrey \n  8.- Precios Brasil \n' +
                    '  9.- Precios Japón \n  10.- Precios Australia - Melbourne  \n' +
                    '  11.- Precios Australia - Gold Coast \n  12.- Precios Australia - Perth \n' +
                    '  13.- Precios Nueva Zelanda - Wellington \n  14.- Precios Nueva Zelanda - Auckland \n' +
                    '  15.- Precios Singapur \n  16.- Precios Tailandia \n  17.- Comparación Global \n' +
                    '  18.- Salir'
                    )
            else:
                print('Valor inválido, por favor, vuelva a intentarlo')






    elif entrada == '9':

        print('')
        print('Guns N Roses en Japón - Saitama, Saitama Súper Arena, 5 de Noviembre 2022')
        print(TABLAJAPON)
        subentrada = 'a'


        while subentrada != '3':

            print('\n---------------------------------------------------------------------------\n')
            subentrada = input(
                '\nSubmenú, opciones para elegir\n' +
                '  1.- Obtener valores de entradas en otra divisa \n' +
                '  2.- Obtener paquetes de viajes hacia Japón - Saitama \n' +
                '  3.- Volver al Menú Principal\nPor favor, ingrese la opción que le parezca conveniente: '
                )
            print('\n---------------------------------------------------------------------------\n')


            if subentrada == '1':
                preciosconvertidosJP, nombrecortonuevamoneda = cambio_moneda(
                    'https://cuex.com/es/jpy-usd',valores_finales_japon
                    )
                tabla = pd.DataFrame({'Sector: ': lugares_finales_japon,
                                        'Valor: ': preciosconvertidosJP,
                                        'Moneda: ': nombrecortonuevamoneda[0]}
                                        )
                print('\n---------------------------------------------------------------------------\n')
                print('Guns N Roses en Japón - Saitama, Saitama Súper Arena, 5 de Noviembre 2022')
                print(tabla)
                print('')


            elif subentrada == '2':
                nombre_hoteles, direcciones_hoteles, precios_paquetes, dias_viaje, paises_abre = precios_paquetes_de_viajes('Tokio Japon')
                precios_paquetes_finales, nombrecortonuevamoneda = cambio_moneda('https://cuex.com/es/clp-usd',precios_paquetes)

                print('\n---------------------------------------------------------------------------\n')
                print('Precios de paquetes de viajes hacia Tokio Japón, vuelo y hotel\n')
                a = 0
                while a < 3:
                    print('Nombre del Hotel: ' + nombre_hoteles[a] + ', ' + direcciones_hoteles[a] + '; Lugares: ' + paises_abre)
                    print('Precio: ' + precios_paquetes_finales[a] + ' '+ nombrecortonuevamoneda[0] + ', Por persona')
                    print('\n')
                    a = a + 1


            elif subentrada == '3':
                print('Volviendo al menú principal')
                print('\n---------------------------------------------------------------------------\n')
                #acá se imprime el menú, aunque no se sale del ciclo principal
                print(
                    'Menú Principal, opciones para elegir \n  1.- Precios Chile \n' +
                    '  2.- Precios Argentina \n  3.- Precios Uruguay \n  4.- Precios Perú \n' +
                    '  5.- Precios Colombia \n  6.- Precios México - Mérida \n' +
                    '  7.- Precios México - Monterrey \n  8.- Precios Brasil \n' +
                    '  9.- Precios Japón \n  10.- Precios Australia - Melbourne  \n' +
                    '  11.- Precios Australia - Gold Coast \n  12.- Precios Australia - Perth \n' +
                    '  13.- Precios Nueva Zelanda - Wellington \n  14.- Precios Nueva Zelanda - Auckland \n' +
                    '  15.- Precios Singapur \n  16.- Precios Tailandia \n  17.- Comparación Global \n' +
                    '  18.- Salir'
                    )
            else:
                print('Valor inválido, por favor, vuelva a intentarlo')






    elif entrada == '10':

        print('')
        print('Guns N Roses en Australia - Melbourne, Estadio Melbourne Cricket Ground, 3 de Diciembre 2022')
        print(TABLAAUSTRALIA1)
        subentrada = 'a'


        while subentrada != '3':

            print('\n---------------------------------------------------------------------------\n')
            subentrada = input(
                '\nSubmenú, opciones para elegir\n' +
                '  1.- Obtener valores de entradas en otra divisa \n' +
                '  2.- Obtener paquetes de viajes hacia Australia - Melbourne \n' +
                '  3.- Volver al Menú Principal\nPor favor, ingrese la opción que le parezca conveniente: '
                )
            print('\n---------------------------------------------------------------------------\n')


            if subentrada == '1':
                preciosconvertidosAUS1, nombrecortonuevamoneda = cambio_moneda(
                    'https://cuex.com/es/aud-usd',valores_finales_australia1
                    )
                tabla = pd.DataFrame({'Sector: ': lugares_finales_australia1,
                                        'Valor: ': preciosconvertidosAUS1,
                                        'Moneda: ': nombrecortonuevamoneda[0]}
                                        )
                print('\n---------------------------------------------------------------------------\n')
                print('Guns N Roses en Australia - Melbourne, Estadio Melbourne Cricket Ground, 3 de Diciembre 2022')
                print(tabla)
                print('')


            elif subentrada == '2':
                nombre_hoteles, direcciones_hoteles, precios_paquetes, dias_viaje, paises_abre = precios_paquetes_de_viajes('Melbourne Australia')
                precios_paquetes_finales, nombrecortonuevamoneda = cambio_moneda('https://cuex.com/es/clp-usd',precios_paquetes)

                print('\n---------------------------------------------------------------------------\n')
                print('Precios de paquetes de viajes hacia Melbourne Australia, vuelo y hotel\n')
                a = 0
                while a < 3:
                    print('Nombre del Hotel: ' + nombre_hoteles[a] + ', ' + direcciones_hoteles[a] + '; Lugares: ' + paises_abre)
                    print('Precio: ' + precios_paquetes_finales[a] + ' '+ nombrecortonuevamoneda[0] + ', Por persona')
                    print('\n')
                    a = a + 1
            

            elif subentrada == '3':
                print('Volviendo al menú principal')
                print('\n---------------------------------------------------------------------------\n')
                #acá se imprime el menú, aunque no se sale del ciclo principal
                print(
                    'Menú Principal, opciones para elegir \n  1.- Precios Chile \n' +
                    '  2.- Precios Argentina \n  3.- Precios Uruguay \n  4.- Precios Perú \n' +
                    '  5.- Precios Colombia \n  6.- Precios México - Mérida \n' +
                    '  7.- Precios México - Monterrey \n  8.- Precios Brasil \n' +
                    '  9.- Precios Japón \n  10.- Precios Australia - Melbourne  \n' +
                    '  11.- Precios Australia - Gold Coast \n  12.- Precios Australia - Perth \n' +
                    '  13.- Precios Nueva Zelanda - Wellington \n  14.- Precios Nueva Zelanda - Auckland \n' +
                    '  15.- Precios Singapur \n  16.- Precios Tailandia \n  17.- Comparación Global \n' +
                    '  18.- Salir'
                    )
            else:
                print('Valor inválido, por favor, vuelva a intentarlo')


    elif entrada == '11':

        print('')
        print('Guns N Roses en Australia - Gold Coast, Estadio Metricon, 24 de Noviembre 2022')
        print(TABLAAUSTRALIA2)
        subentrada = 'a'


        while subentrada != '3':

            print('\n---------------------------------------------------------------------------\n')
            subentrada = input(
                '\nSubmenú, opciones para elegir\n' +
                '  1.- Obtener valores de entradas en otra divisa \n' +
                '  2.- Obtener paquetes de viajes hacia Australia - Gold Coast \n' +
                '  3.- Volver al Menú Principal\nPor favor, ingrese la opción que le parezca conveniente: '
                )
            print('\n---------------------------------------------------------------------------\n')


            if subentrada == '1':
                preciosconvertidosAUS2, nombrecortonuevamoneda = cambio_moneda(
                    'https://cuex.com/es/aud-usd',valores_finales_australia2
                    )
                tabla = pd.DataFrame({'Sector: ': lugares_finales_australia2,
                                        'Valor: ': preciosconvertidosAUS2,
                                        'Moneda: ': nombrecortonuevamoneda[0]}
                                        )
                print('\n---------------------------------------------------------------------------\n')
                print('Guns N Roses en Australia - Gold Coast, Estadio Metricon, 24 de Noviembre 2022')
                print(tabla)
                print('')


            elif subentrada == '2':
                nombre_hoteles, direcciones_hoteles, precios_paquetes, dias_viaje, paises_abre = precios_paquetes_de_viajes('Brisbane Australia')
                precios_paquetes_finales, nombrecortonuevamoneda = cambio_moneda('https://cuex.com/es/clp-usd',precios_paquetes)

                print('\n---------------------------------------------------------------------------\n')
                print('Precios de paquetes de viajes hacia Brisbane Australia, vuelo y hotel\n')
                a = 0
                while a < 3:
                    print('Nombre del Hotel: ' + nombre_hoteles[a] + ', ' + direcciones_hoteles[a] + '; Lugares: ' + paises_abre)
                    print('Precio: ' + precios_paquetes_finales[a] + ' '+ nombrecortonuevamoneda[0] + ', Por persona')
                    print('\n')
                    a = a + 1


            elif subentrada == '3':
                print('Volviendo al menú principal')
                print('\n---------------------------------------------------------------------------\n')
                #acá se imprime el menú, aunque no se sale del ciclo principal
                print(
                    'Menú Principal, opciones para elegir \n  1.- Precios Chile \n' +
                    '  2.- Precios Argentina \n  3.- Precios Uruguay \n  4.- Precios Perú \n' +
                    '  5.- Precios Colombia \n  6.- Precios México - Mérida \n' +
                    '  7.- Precios México - Monterrey \n  8.- Precios Brasil \n' +
                    '  9.- Precios Japón \n  10.- Precios Australia - Melbourne  \n' +
                    '  11.- Precios Australia - Gold Coast \n  12.- Precios Australia - Perth \n' +
                    '  13.- Precios Nueva Zelanda - Wellington \n  14.- Precios Nueva Zelanda - Auckland \n' +
                    '  15.- Precios Singapur \n  16.- Precios Tailandia \n  17.- Comparación Global \n' +
                    '  18.- Salir'
                    )
            else:
                print('Valor inválido, por favor, vuelva a intentarlo')






    elif entrada == '12':

        print('')
        print('Guns N Roses en Australia - Perth, Estadio Optus, 18 de Noviembre 2022')
        print(TABLAAUSTRALIA3)
        subentrada = 'a'


        while subentrada != '3':

            print('\n---------------------------------------------------------------------------\n')
            subentrada = input(
                '\nSubmenú, opciones para elegir\n' +
                '  1.- Obtener valores de entradas en otra divisa \n' +
                '  2.- Obtener paquetes de viajes hacia Australia - Perth \n' +
                '  3.- Volver al Menú Principal\nPor favor, ingrese la opción que le parezca conveniente: '
                )
            print('\n---------------------------------------------------------------------------\n')


            if subentrada == '1':
                preciosconvertidosAUS3, nombrecortonuevamoneda = cambio_moneda(
                    'https://cuex.com/es/aud-usd',valores_finales_australia3
                    )
                tabla = pd.DataFrame({'Sector: ': lugares_finales_australia3,
                                        'Valor: ': preciosconvertidosAUS3,
                                        'Moneda: ': nombrecortonuevamoneda[0]}
                                        )
                print('\n---------------------------------------------------------------------------\n')
                print('Guns N Roses en Australia - Perth, Estadio Optus, 18 de Noviembre 2022')
                print(tabla)
                print('')


            elif subentrada == '2':
                nombre_hoteles, direcciones_hoteles, precios_paquetes, dias_viaje, paises_abre = precios_paquetes_de_viajes('Perth Australia')
                precios_paquetes_finales, nombrecortonuevamoneda = cambio_moneda('https://cuex.com/es/clp-usd',precios_paquetes)

                print('\n---------------------------------------------------------------------------\n')
                print('Precios de paquetes de viajes hacia Perth Australia, vuelo y hotel\n')
                a = 0
                while a < 3:
                    print('Nombre del Hotel: ' + nombre_hoteles[a] + ', ' + direcciones_hoteles[a] + '; Lugares: ' + paises_abre)
                    print('Precio: ' + precios_paquetes_finales[a] + ' '+ nombrecortonuevamoneda[0] + ', Por persona')
                    print('\n')
                    a = a + 1


            elif subentrada == '3':
                print('Volviendo al menú principal')
                print('\n---------------------------------------------------------------------------\n')
                #acá se imprime el menú, aunque no se sale del ciclo principal
                print(
                    'Menú Principal, opciones para elegir \n  1.- Precios Chile \n' +
                    '  2.- Precios Argentina \n  3.- Precios Uruguay \n  4.- Precios Perú \n' +
                    '  5.- Precios Colombia \n  6.- Precios México - Mérida \n' +
                    '  7.- Precios México - Monterrey \n  8.- Precios Brasil \n' +
                    '  9.- Precios Japón \n  10.- Precios Australia - Melbourne  \n' +
                    '  11.- Precios Australia - Gold Coast \n  12.- Precios Australia - Perth \n' +
                    '  13.- Precios Nueva Zelanda - Wellington \n  14.- Precios Nueva Zelanda - Auckland \n' +
                    '  15.- Precios Singapur \n  16.- Precios Tailandia \n  17.- Comparación Global \n' +
                    '  18.- Salir'
                    )
            else:
                print('Valor inválido, por favor, vuelva a intentarlo')






    elif entrada == '13':

        print('')
        print('Guns N Roses en Nueva Zelanda - Wellington, Estadio Sky, 8 de Diciembre 2022')
        print(TABLANUEVAZELANDA1)
        subentrada = 'a'


        while subentrada != '3':

            print('\n---------------------------------------------------------------------------\n')
            subentrada = input(
                '\nSubmenú, opciones para elegir\n' +
                '  1.- Obtener valores de entradas en otra divisa \n' +
                '  2.- Obtener paquetes de viajes hacia Nueva Zelanda - Wellington \n' +
                '  3.- Volver al Menú Principal\nPor favor, ingrese la opción que le parezca conveniente: '
                )
            print('\n---------------------------------------------------------------------------\n')


            if subentrada == '1':
                preciosconvertidosNZ1, nombrecortonuevamoneda = cambio_moneda(
                    'https://cuex.com/es/nzd-usd',valores_finales_newzealand1
                    )
                tabla = pd.DataFrame({'Sector: ': lugares_finales_newzealand1,
                                        'Valor: ': preciosconvertidosNZ1,
                                        'Moneda: ': nombrecortonuevamoneda[0]}
                                        )
                print('\n---------------------------------------------------------------------------\n')
                print('Guns N Roses en Nueva Zelanda - Wellington, Estadio Sky, 8 de Diciembre 2022')
                print(tabla)
                print('')


            elif subentrada == '2':
                nombre_hoteles, direcciones_hoteles, precios_paquetes, dias_viaje, paises_abre = precios_paquetes_de_viajes('Wellington Nueva Zelanda')
                precios_paquetes_finales, nombrecortonuevamoneda = cambio_moneda('https://cuex.com/es/clp-usd',precios_paquetes)

                print('\n---------------------------------------------------------------------------\n')
                print('Precios de paquetes de viajes hacia Wellington Nueva Zelanda, vuelo y hotel\n')
                a = 0
                while a < 3:
                    print('Nombre del Hotel: ' + nombre_hoteles[a] + ', ' + direcciones_hoteles[a] + '; Lugares: ' + paises_abre)
                    print('Precio: ' + precios_paquetes_finales[a] + ' '+ nombrecortonuevamoneda[0] + ', Por persona')
                    print('\n')
                    a = a + 1


            elif subentrada == '3':
                print('Volviendo al menú principal')
                print('\n---------------------------------------------------------------------------\n')
                #acá se imprime el menú, aunque no se sale del ciclo principal
                print(
                    'Menú Principal, opciones para elegir \n  1.- Precios Chile \n' +
                    '  2.- Precios Argentina \n  3.- Precios Uruguay \n  4.- Precios Perú \n' +
                    '  5.- Precios Colombia \n  6.- Precios México - Mérida \n' +
                    '  7.- Precios México - Monterrey \n  8.- Precios Brasil \n' +
                    '  9.- Precios Japón \n  10.- Precios Australia - Melbourne  \n' +
                    '  11.- Precios Australia - Gold Coast \n  12.- Precios Australia - Perth \n' +
                    '  13.- Precios Nueva Zelanda - Wellington \n  14.- Precios Nueva Zelanda - Auckland \n' +
                    '  15.- Precios Singapur \n  16.- Precios Tailandia \n  17.- Comparación Global \n' +
                    '  18.- Salir'
                    )
            else:
                print('Valor inválido, por favor, vuelva a intentarlo')






    elif entrada == '14':

        print('')
        print('Guns N Roses en Nueva Zelanda - Auckland, Estadio Eden Park, 10 de Diciembre 2022')
        print(TABLANUEVAZELANDA2)
        subentrada = 'a'


        while subentrada != '3':

            print('\n---------------------------------------------------------------------------\n')
            subentrada = input(
                '\nSubmenú, opciones para elegir\n' +
                '  1.- Obtener valores de entradas en otra divisa \n' +
                '  2.- Obtener paquetes de viajes hacia Nueva Zelanda - Auckland \n' +
                '  3.- Volver al Menú Principal\nPor favor, ingrese la opción que le parezca conveniente: '
                )
            print('\n---------------------------------------------------------------------------\n')


            if subentrada == '1':
                preciosconvertidosNZ2, nombrecortonuevamoneda = cambio_moneda(
                    'https://cuex.com/es/nzd-usd',valores_finales_newzealand2
                    )
                tabla = pd.DataFrame({'Sector: ': lugares_finales_newzealand2,
                                        'Valor: ': preciosconvertidosNZ2,
                                        'Moneda: ': nombrecortonuevamoneda[0]}
                                        )
                print('\n---------------------------------------------------------------------------\n')
                print('Guns N Roses en Nueva Zelanda - Auckland, Estadio Eden Park, 10 de Diciembre 2022')
                print(tabla)
                print('')


            elif subentrada == '2':
                nombre_hoteles, direcciones_hoteles, precios_paquetes, dias_viaje, paises_abre = precios_paquetes_de_viajes('Auckland Nueva Zelanda')
                precios_paquetes_finales, nombrecortonuevamoneda = cambio_moneda('https://cuex.com/es/clp-usd',precios_paquetes)

                print('\n---------------------------------------------------------------------------\n')
                print('Precios de paquetes de viajes hacia Auckland Nueva Zelanda, vuelo y hotel\n')
                a = 0
                while a < 3:
                    print('Nombre del Hotel: ' + nombre_hoteles[a] + ', ' + direcciones_hoteles[a] + '; Lugares: ' + paises_abre)
                    print('Precio: ' + precios_paquetes_finales[a] + ' '+ nombrecortonuevamoneda[0] + ', Por persona')
                    print('\n')
                    a = a + 1



            elif subentrada == '3':
                print('Volviendo al menú principal')
                print('\n---------------------------------------------------------------------------\n')
                #acá se imprime el menú, aunque no se sale del ciclo principal
                print(
                    'Menú Principal, opciones para elegir \n  1.- Precios Chile \n' +
                    '  2.- Precios Argentina \n  3.- Precios Uruguay \n  4.- Precios Perú \n' +
                    '  5.- Precios Colombia \n  6.- Precios México - Mérida \n' +
                    '  7.- Precios México - Monterrey \n  8.- Precios Brasil \n' +
                    '  9.- Precios Japón \n  10.- Precios Australia - Melbourne  \n' +
                    '  11.- Precios Australia - Gold Coast \n  12.- Precios Australia - Perth \n' +
                    '  13.- Precios Nueva Zelanda - Wellington \n  14.- Precios Nueva Zelanda - Auckland \n' +
                    '  15.- Precios Singapur \n  16.- Precios Tailandia \n  17.- Comparación Global \n' +
                    '  18.- Salir'
                    )
            else:
                print('Valor inválido, por favor, vuelva a intentarlo')






    elif entrada == '15':

        print('')
        print('Guns N Roses en Singapur - Singapore, Estadio Nacional de Singapur, 12 de Noviembre 2022')
        print(TABLASINGAPURE)
        subentrada = 'a'


        while subentrada != '3':

            print('\n---------------------------------------------------------------------------\n')
            subentrada = input(
                '\nSubmenú, opciones para elegir\n' +
                '  1.- Obtener valores de entradas en otra divisa \n' +
                '  2.- Obtener paquetes de viajes hacia Singapur - Singapore \n' +
                '  3.- Volver al Menú Principal\nPor favor, ingrese la opción que le parezca conveniente: '
                )
            print('\n---------------------------------------------------------------------------\n')


            if subentrada == '1':
                preciosconvertidosSING, nombrecortonuevamoneda = cambio_moneda(
                    'https://cuex.com/es/sgd-usd',valores_finales_singapore
                    )
                tabla = pd.DataFrame({'Sector: ': lugares_finales_singapore,
                                        'Valor: ': preciosconvertidosSING,
                                        'Moneda: ': nombrecortonuevamoneda[0]}
                                        )
                print('\n---------------------------------------------------------------------------\n')
                print('Guns N Roses en Singapur - Singapore, Estadio Nacional de Singapur, 12 de Noviembre 2022')
                print(tabla)
                print('')


            elif subentrada == '2':
                nombre_hoteles, direcciones_hoteles, precios_paquetes, dias_viaje, paises_abre = precios_paquetes_de_viajes('XSP')
                precios_paquetes_finales, nombrecortonuevamoneda = cambio_moneda('https://cuex.com/es/clp-usd',precios_paquetes)

                print('\n---------------------------------------------------------------------------\n')
                print('Precios de paquetes de viajes hacia Singapore, vuelo y hotel\n')
                a = 0
                while a < 3:
                    print('Nombre del Hotel: ' + nombre_hoteles[a] + ', ' + direcciones_hoteles[a] + '; Lugares: ' + paises_abre)
                    print('Precio: ' + precios_paquetes_finales[a] + ' '+ nombrecortonuevamoneda[0] + ', Por persona')
                    print('\n')
                    a = a + 1


            elif subentrada == '3':
                print('Volviendo al menú principal')
                print('\n---------------------------------------------------------------------------\n')
                #acá se imprime el menú, aunque no se sale del ciclo principal
                print(
                    'Menú Principal, opciones para elegir \n  1.- Precios Chile \n' +
                    '  2.- Precios Argentina \n  3.- Precios Uruguay \n  4.- Precios Perú \n' +
                    '  5.- Precios Colombia \n  6.- Precios México - Mérida \n' +
                    '  7.- Precios México - Monterrey \n  8.- Precios Brasil \n' +
                    '  9.- Precios Japón \n  10.- Precios Australia - Melbourne  \n' +
                    '  11.- Precios Australia - Gold Coast \n  12.- Precios Australia - Perth \n' +
                    '  13.- Precios Nueva Zelanda - Wellington \n  14.- Precios Nueva Zelanda - Auckland \n' +
                    '  15.- Precios Singapur \n  16.- Precios Tailandia \n  17.- Comparación Global \n' +
                    '  18.- Salir'
                    )
            else:
                print('Valor inválido, por favor, vuelva a intentarlo')






    elif entrada == '16':

        print('')
        print('Guns N Roses en Tailandia - Bangkok, Estadio SCG, 9 de Noviembre 2022')
        print(TABLATAILANDIA)
        subentrada = 'a'


        while subentrada != '3':

            print('\n---------------------------------------------------------------------------\n')
            subentrada = input(
                '\nSubmenú, opciones para elegir\n' +
                '  1.- Obtener valores de entradas en otra divisa \n' +
                '  2.- Obtener paquetes de viajes hacia Tailandia - Bangkok \n' +
                '  3.- Volver al Menú Principal\nPor favor, ingrese la opción que le parezca conveniente: '
                )
            print('\n---------------------------------------------------------------------------\n')


            if subentrada == '1':
                preciosconvertidosTH, nombrecortonuevamoneda = cambio_moneda(
                    'https://cuex.com/es/thb-usd',valores_finales_tailandia
                    )
                tabla = pd.DataFrame({'Sector: ': lugares_finales_tailandia,
                                        'Valor: ': preciosconvertidosTH,
                                        'Moneda: ': nombrecortonuevamoneda[0]}
                                        )
                print('\n---------------------------------------------------------------------------\n')
                print('Guns N Roses en Tailandia - Bangkok, Estadio SCG, 9 de Noviembre 2022')
                print(tabla)
                print('')


            elif subentrada == '2':
                nombre_hoteles, direcciones_hoteles, precios_paquetes, dias_viaje, paises_abre = precios_paquetes_de_viajes('Bangkok Tailandia')
                precios_paquetes_finales, nombrecortonuevamoneda = cambio_moneda('https://cuex.com/es/clp-usd',precios_paquetes)

                print('\n---------------------------------------------------------------------------\n')
                print('Precios de paquetes de viajes hacia Bangkok Tailandia, vuelo y hotel\n')
                a = 0
                while a < 3:
                    print('Nombre del Hotel: ' + nombre_hoteles[a] + ', ' + direcciones_hoteles[a] + '; Lugares: ' + paises_abre)
                    print('Precio: ' + precios_paquetes_finales[a] + ' '+ nombrecortonuevamoneda[0] + ', Por persona')
                    print('\n')
                    a = a + 1



            elif subentrada == '3':
                print('Volviendo al menú principal')
                print('\n---------------------------------------------------------------------------\n')
                #acá se imprime el menú, aunque no se sale del ciclo principal
                print(
                    'Menú Principal, opciones para elegir \n  1.- Precios Chile \n' +
                    '  2.- Precios Argentina \n  3.- Precios Uruguay \n  4.- Precios Perú \n' +
                    '  5.- Precios Colombia \n  6.- Precios México - Mérida \n' +
                    '  7.- Precios México - Monterrey \n  8.- Precios Brasil \n' +
                    '  9.- Precios Japón \n  10.- Precios Australia - Melbourne  \n' +
                    '  11.- Precios Australia - Gold Coast \n  12.- Precios Australia - Perth \n' +
                    '  13.- Precios Nueva Zelanda - Wellington \n  14.- Precios Nueva Zelanda - Auckland \n' +
                    '  15.- Precios Singapur \n  16.- Precios Tailandia \n  17.- Comparación Global \n' +
                    '  18.- Salir'
                    )
            else:
                print('Valor inválido, por favor, vuelva a intentarlo')






    elif entrada == '17':

        subentrada = 'a'


        while subentrada != '3':

            subentrada = input(
                'Sub menú de comparaciones generales\n  1.- Precios Mayores \n' +
                '  2.- Precios Menores \n  3.- Volver al menú principal \n' +
                'Ingrese el valor acá: '
                )
            print('\n---------------------------------------------------------------------------\n')


            if subentrada == '1':

                #lista con las listas de valores de cada país en el orden establecido
                valores_paises_originales = [
                    valores_finales_chile,valores_finales_argentina,
                    valores_finales_uruguay,valores_finales_peru,
                    valores_finales_colombia,valores_finales_mexico1,
                    valores_finales_mexico2,valores_finales_brasil,
                    valores_finales_japon,valores_finales_australia1,
                    valores_finales_australia2,valores_finales_australia3,
                    valores_finales_newzealand1,valores_finales_newzealand2,
                    valores_finales_singapore,valores_finales_tailandia
                    ]
                #aplico función para ordenar crecientemente las listas de valores de cada pais
                a = 0 
                valores_paises_originales_orden_creciente = list()
                while a < len(valores_paises_originales):
                    valores_paises_originales_orden_creciente.append(
                        ordenar_precios(valores_paises_originales[a])
                        )
                    a += 1
                #lista solo con los precios mayores de cada pais, en el orden establecido
                valores_mayores_paises_moneoriginal = list()
                a = 0
                while a < len(valores_paises_originales_orden_creciente):
                    valores_mayores_paises_moneoriginal.append(
                        valores_paises_originales_orden_creciente[a][-1]
                        )
                    a +=1
                #se solicita al usuario el nombre del pais para comenzar el WS
                monedaparacambiar = input('Ingrese el nombre del pais a cambiar de moneda: ')
                print(
                    '\nPor favor espere, proceso puede demorar varios minutos\n\nIgnore los ' +
                    'siguientes datos del proceso\n\n---------------------------------------' +
                    '------------------------------------'
                    )
                #urles ordenados para la funcion cambiomone_max_min_valor
                urles_cuex_ordenadas = [
                    'https://cuex.com/es/clp-usd','https://cuex.com/es/ars-usd',
                    'https://cuex.com/es/uyu-usd','https://cuex.com/es/pen-usd',
                    'https://cuex.com/es/cop-usd','https://cuex.com/es/mxn-usd',
                    'https://cuex.com/es/mxn-usd','https://cuex.com/es/brl-usd',
                    'https://cuex.com/es/jpy-usd','https://cuex.com/es/aud-usd',
                    'https://cuex.com/es/aud-usd','https://cuex.com/es/aud-usd',
                    'https://cuex.com/es/nzd-usd','https://cuex.com/es/nzd-usd',
                    'https://cuex.com/es/sgd-usd','https://cuex.com/es/thb-usd'
                    ]
                #proceso para convertir cada valor de la moneda original a la moneda general
                valores_mayores_paises_monedacambiada = list()
                a = 0
                while a < len(valores_mayores_paises_moneoriginal):
                    valores_mayores_paises_monedacambiada.append(
                        cambiomone_max_min_valor(
                            urles_cuex_ordenadas[a],valores_mayores_paises_moneoriginal[a],
                            monedaparacambiar
                            )
                        )
                    a += 1
                #lista con los nombres de los paises para utilizarlos en la tabla
                nombrespaisestabla = [
                    'Chile','Argentina','Uruguay','Perú','Colombia',
                    'México - Mérida','México - Monterrey','Brasil',
                    'Japón','Australia - Melbourne','Australia - Gold Coast',
                    'Australia - Perth','Nueva Zelanda - Wellington',
                    'Nueva Zelanda - Auckland','Singapur','Tailandia'
                    ]
                #lista con los nombres de los paises para utilizarlos en el gráfico
                nombrespaisesgrafico = [
                    'Chile','Argentina','Uruguay','Perú','Colombia',
                    'México\nMérida','México\nMonterey','Brasil','Japón',
                    'Aus\nMelbourne','Aus\nGold Coast','Aus\nPerth',
                    'NZ\nWellington','NZ\nAuckland','Singapur','Tailandia'
                    ]
                #lista con el nombre abreviado de la moneda ingresada
                cortonombre = nombrecorto_monedanueva('https://cuex.com/es/clp-usd',monedaparacambiar)
                #tabla precios mayores globales en la moneda determinada
                tabla_global_mayores_precios = pd.DataFrame({'Paises: ': nombrespaisestabla,
                                                            'Valor Mayor:': valores_mayores_paises_monedacambiada,
                                                            'Moneda: ': cortonombre[0]}
                                                            )
                print(
                    '\n---------------------------------------------------------------------------' +
                    '\n\nTabla con los precios mayores de cada concierto de Guns N Roses en la misma divisa'
                    )
                print(tabla_global_mayores_precios)
                print(
                    '\nCierre la ventana del gráfico para continuar el proceso del programa\n' 
                    '---------------------------------------------------------------------------\n'
                    )
                #proceso de modificaci+on de los valores para el correcto funcionamiento de matplotlib
                tabla_grafico = list()
                a = 0
                while a < len(valores_mayores_paises_monedacambiada):
                    tabla_grafico.append(float(valores_mayores_paises_monedacambiada[a]
                                                .replace('.','').replace(',','.'))
                                                )
                    a += 1
                #grafico de barra
                plt.figure(figsize=(18,9),dpi=100)
                plt.bar(nombrespaisesgrafico,tabla_grafico, alpha = 0.4)
                plt.title('Mayores precios de los conciertos en la divisa ingresada')
                plt.xlabel('Países de la gira')
                plt.ylabel('Precios')
                plt.show()



            elif subentrada == '2':


                #lista con las listas de valores de cada país en el orden establecido
                valores_paises_originales = [
                    valores_finales_chile,valores_finales_argentina,
                    valores_finales_uruguay,valores_finales_peru,
                    valores_finales_colombia,valores_finales_mexico1,
                    valores_finales_mexico2,valores_finales_brasil,
                    valores_finales_japon,valores_finales_australia1,
                    valores_finales_australia2,valores_finales_australia3,
                    valores_finales_newzealand1,valores_finales_newzealand2,
                    valores_finales_singapore,valores_finales_tailandia
                    ]
                #aplico función para ordenar crecientemente las listas de valores de cada pais
                a = 0 
                valores_paises_originales_orden_creciente = list()
                while a < len(valores_paises_originales):
                    valores_paises_originales_orden_creciente.append(
                        ordenar_precios(valores_paises_originales[a])
                        )
                    a += 1
                #lista solo con los precios menores de cada pais, en el orden establecido
                #notar que en los precios de chile, el menor es de silla de ruedas (no publico general)
                valores_menores_paises_moneoriginal = list()
                valores_menores_paises_moneoriginal.append(
                    valores_paises_originales_orden_creciente[0][2]
                    )
                a = 1
                while a < len(valores_paises_originales_orden_creciente):
                    valores_menores_paises_moneoriginal.append(
                        valores_paises_originales_orden_creciente[a][0]
                        )
                    a += 1
                #se solicita al usuario el nombre del pais para comenzar el web scraping
                monedaparacambiar = input('Ingrese el nombre del pais a cambiar de moneda: ')
                print(
                    '\nPor favor espere, proceso puede demorar varios minutos\n\nIgnore los ' +
                    'siguientes datos del proceso\n\n---------------------------------------' +
                    '------------------------------------'
                    )
                #urles ordenados para la funcion cambiomone_max_min_valor
                urles_cuex_ordenadas = [
                    'https://cuex.com/es/clp-usd','https://cuex.com/es/ars-usd',
                    'https://cuex.com/es/uyu-usd','https://cuex.com/es/pen-usd',
                    'https://cuex.com/es/cop-usd','https://cuex.com/es/mxn-usd',
                    'https://cuex.com/es/mxn-usd','https://cuex.com/es/brl-usd',
                    'https://cuex.com/es/jpy-usd','https://cuex.com/es/aud-usd',
                    'https://cuex.com/es/aud-usd','https://cuex.com/es/aud-usd',
                    'https://cuex.com/es/nzd-usd','https://cuex.com/es/nzd-usd',
                    'https://cuex.com/es/sgd-usd','https://cuex.com/es/thb-usd'
                    ]
                #proceso para convertir cada valor de la moneda original a la moneda general
                valores_menores_paises_monedacambiada = list()
                a = 0
                while a < len(valores_menores_paises_moneoriginal):
                    valores_menores_paises_monedacambiada.append(
                        cambiomone_max_min_valor(
                            urles_cuex_ordenadas[a],valores_menores_paises_moneoriginal[a],
                            monedaparacambiar
                            )
                        )
                    a += 1
                #lista con los nombres de los paises para utilizarlos en la tabla
                nombrespaisestabla = [
                    'Chile','Argentina','Uruguay','Perú','Colombia',
                    'México - Mérida','México - Monterrey','Brasil',
                    'Japón','Australia - Melbourne','Australia - Gold Coast',
                    'Australia - Perth','Nueva Zelanda - Wellington',
                    'Nueva Zelanda - Auckland','Singapur','Tailandia'
                    ]
                #lista con los nomnbres de los paises para el gráfico
                nombrespaisesgrafico = [
                    'Chile','Argentina','Uruguay','Perú','Colombia',
                    'México\nMérida','México\nMonterey','Brasil','Japón',
                    'Aus\nMelbourne','Aus\nGold Coast','Aus\nPerth',
                    'NZ\nWellington','NZ\nAuckland','Singapur','Tailandia'
                    ]
                #lista con el nombre abreviado de la moneda ingresada
                cortonombre = nombrecorto_monedanueva('https://cuex.com/es/clp-usd',monedaparacambiar)
                #tabla precios mayores globales en la moeda determinada
                tabla_global_menores_precios = pd.DataFrame({'Paises: ': nombrespaisestabla,
                                                            'Valor Menor:': valores_menores_paises_monedacambiada,
                                                            'Moneda: ': cortonombre[0]}
                                                            )
                print(
                    '\n---------------------------------------------------------------------------' +
                    '\n\nTabla con los precios mayores de cada concierto de Guns N Roses en la misma divisa'
                    )
                print(tabla_global_menores_precios)
                print(
                    '\nCierre la ventana del gráfico para continuar el proceso del programa\n' +
                    '---------------------------------------------------------------------------\n'
                    )
                #proceso de modificación de los valores para el correcto funcionamiento de matplotlib
                tabla_grafico = list()
                a = 0
                while a < len(valores_menores_paises_monedacambiada):
                    tabla_grafico.append(
                        float(valores_menores_paises_monedacambiada[a].replace('.','')
                                .replace(',','.')
                                )
                        )
                    a += 1
                #gráfico de barra
                plt.figure(figsize=(18,9),dpi=100)
                plt.bar(nombrespaisesgrafico,tabla_grafico, alpha = 0.4)
                plt.title('Menores precios de los conciertos en la divisa ingresada')
                plt.xlabel('Países de la gira')
                plt.ylabel('Precios')
                plt.show()


            elif subentrada == '3':
                print(
                    'Menú Principal, opciones para elegir \n  1.- Precios Chile \n' +
                    '  2.- Precios Argentina \n  3.- Precios Uruguay \n  4.- Precios Perú \n' +
                    '  5.- Precios Colombia \n  6.- Precios México - Mérida \n' +
                    '  7.- Precios México - Monterrey \n  8.- Precios Brasil \n' +
                    '  9.- Precios Japón \n  10.- Precios Australia - Melbourne  \n' +
                    '  11.- Precios Australia - Gold Coast \n  12.- Precios Australia - Perth \n' +
                    '  13.- Precios Nueva Zelanda - Wellington \n  14.- Precios Nueva Zelanda - Auckland \n' +
                    '  15.- Precios Singapur \n  16.- Precios Tailandia \n  17.- Comparación Global \n' +
                    '  18.- Salir'
                    )


            else:
                print('Valor inválido, por favor, vuelva a intentarlo')






    elif entrada == '18':
        print('Terminando Proceso\n \n---------------------------------------------------------------------------')






    else:
        print('El valor ingresado no es válido, por favor, intente otra vez')
        print('\n---------------------------------------------------------------------------\n')
        print(
            'Menú Principal, opciones para elegir \n  1.- Precios Chile \n' +
            '  2.- Precios Argentina \n  3.- Precios Uruguay \n  4.- Precios Perú \n' +
            '  5.- Precios Colombia \n  6.- Precios México - Mérida \n' +
            '  7.- Precios México - Monterrey \n  8.- Precios Brasil \n' +
            '  9.- Precios Japón \n  10.- Precios Australia - Melbourne  \n' +
            '  11.- Precios Australia - Gold Coast \n  12.- Precios Australia - Perth \n' +
            '  13.- Precios Nueva Zelanda - Wellington \n  14.- Precios Nueva Zelanda - Auckland \n' +
            '  15.- Precios Singapur \n  16.- Precios Tailandia \n  17.- Comparación Global \n' +
            '  18.- Salir'
            )
