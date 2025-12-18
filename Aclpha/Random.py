from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service #---- It is imported for automatic download of driver 
from selenium.webdriver.chrome.options import Options  #------ Options are imported to use it to stop automaticallly closing driver 
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver_service = Service(executable_path=ChromeDriverManager().install()) #---- Auto installs webdriver, no need to give path.

options = webdriver.ChromeOptions()

options.add_experimental_option("detach", True) #-------- It is used in order to stop browser being closed automatically.

driver = webdriver.Chrome(service=driver_service, options=options) 
driver.maximize_window()
#driver.implicitly_wait(10)
driver.get("https://pharmulous.weavers-web.com/payment/aStKSml0L2FGbnVhWWVnRy9TVXNVQT09")
driver.execute_script("window.scrollBy(0,950)")

time.sleep(5)
driver.switch_to.frame(0)

driver.find_element(By.XPATH, "//input[@placeholder='Card number']").send_keys("42424242")
driver.switch_to.default_content()

   
