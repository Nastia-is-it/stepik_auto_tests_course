# import math
# import time
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import Select

#
# link = "http://suninjuly.github.io/selects1.html"
#
# try:
#     browser = webdriver.Chrome()
#     browser.get(link)
#
#     a = int(browser.find_element(By.ID, "num1").text)
#     b = int(browser.find_element(By.ID, "num2").text)
#     s = a + b
#
#     select = Select(browser.find_element(By.TAG_NAME, "select"))
#     select.select_by_value(str(s))
#
#     button = browser.find_element(By.CSS_SELECTOR, "button.btn")
#     button.click()
#
#     # 6. Получаем код из алерта
#     alert = browser.switch_to.alert
#     print("ALERT TEXT:", alert.text)
#
# finally:
#     time.sleep(30)
#     browser.quit()

# # 1. Считываем значение x из элемента с id="input_value"
    # x_element = browser.find_element(By.ID, "input_value")
    # x = x_element.text.strip()
    # y = calc(x)
    #
    # # 2. Прокручиваем страницу к кнопке Submit (она перекрыта футером)
    # button = browser.find_element(By.TAG_NAME, "button")
    # browser.execute_script("return arguments[0].scrollIntoView(true);", button)
    # button.click()
    #
    # # 3. Вводим ответ в текстовое поле
    # answer = browser.find_element(By.ID, "answer")
    # answer.send_keys(y)
    #
    # # 4. Отмечаем чекбокс "I'm the robot"
    # browser.find_element(By.ID, "robotCheckbox").click()
    #
    # # 5. Выбираем радиобаттон "Robots rule!"
    # browser.find_element(By.ID, "robotsRule").click()

#   current_dir = os.path.abspath(os.path.dirname(__file__))  # получаем путь к директории текущего исполняемого файла
#     file_path = os.path.join(current_dir, 'exFile.txt')  # добавляем к этому пути имя файла
#     element = browser.find_element(By.ID, "file")
#     element.send_keys(file_path)
#
# import math
# import time
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
#
# def calc(x):
#     return str(math.log(abs(12 * math.sin(int(x)))))
#
# link = "http://suninjuly.github.io/redirect_accept.html"
#
# try:
#     browser = webdriver.Chrome()
#     browser.get(link)
#
#     # 1. Кликаем кнопку, открывающую новую вкладку
#     browser.find_element(By.TAG_NAME, "button").click()
#
#     # 2. Ждём появления второй вкладки и переключаемся на неё
#     WebDriverWait(browser, 10).until(EC.number_of_windows_to_be(2))
#     browser.switch_to.window(browser.window_handles[-1])
#
#     # 3. Ждём, пока на новой странице появится поле с x
#     WebDriverWait(browser, 10).until(
#         EC.presence_of_element_located((By.ID, "input_value"))
#     )
#
#     # 4. Считываем x и считаем y
#     x = browser.find_element(By.ID, "input_value").text.strip()
#     y = calc(x)
#     print("x =", x, "y =", y)
#
#     # 5. Вводим ответ и отправляем форму
#     browser.find_element(By.ID, "answer").send_keys(y)
#     browser.find_element(By.CSS_SELECTOR, "button.btn").click()
#
#     # 6. Забираем код из алерта
#     alert = browser.switch_to.alert
#     print("КОД:", alert.text)
#     time.sleep(30)
#
# finally:
#     browser.quit()

import math
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def calc(x):
    return str(math.log(abs(12 * math.sin(int(x)))))


link = "http://suninjuly.github.io/explicit_wait2.html"

try:
    browser = webdriver.Chrome()
    browser.get(link)

    # 1. Явное ожидание: ждём, пока цена не станет $100 (не меньше 12 секунд)
    WebDriverWait(browser, 12).until(
        EC.text_to_be_present_in_element((By.ID, "price"), "$100")
    )

    # 2. Нажимаем кнопку "Book"
    browser.find_element(By.ID, "book").click()

    # 3. Решаем математическую задачу
    x = browser.find_element(By.ID, "input_value").text
    y = calc(x)

    # 4. Вводим ответ и отправляем форму
    browser.find_element(By.ID, "answer").send_keys(y)
    browser.find_element(By.ID, "solve").click()

    # 5. Получаем код из алерта
    alert = browser.switch_to.alert
    print("КОД:", alert.text)
    alert.accept()

finally:
    time.sleep(10)
    browser.quit()