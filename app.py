from time import sleep
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service

servico = Service(ChromeDriverManager().install())
navegador = webdriver.Chrome(service=servico)

navegador.get(r'C:\Users\eliezer.gimenes\PycharmProjects\PythonProject\login.html')
navegador.find_element('xpath', '//*[@id="formulario"]/div/input[1]').send_keys('vinicius@gmail.com')
sleep(2)
navegador.find_element('xpath', '//*[@id="formulario"]/div/input[2]').send_keys('vinicius123')
sleep(2)
navegador.find_element('xpath', '//*[@id="formulario"]/div/a/button').click()


navegador.find_element('xpath', '//*[@id="formulario"]/div/input[1]').send_keys('Marcelo Silva')
sleep(2)
navegador.find_element('xpath', '//*[@id="formulario"]/div/input[2]').send_keys('Atibaia')
sleep(2)
navegador.find_element('xpath', '//*[@id="formulario"]/div/input[3]').send_keys('Sao Paulo')
sleep(2)
navegador.find_element('xpath', '//*[@id="formulario"]/div/input[4]').send_keys('Brasil')
sleep(2)
navegador.find_element('xpath', '//*[@id="download"]').click()




sleep(200)
