import allure
import time
import os
import json
import random
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from utilities.other_utils_functions.highlight import highlight_element


class AuditBranchTask:

    def __init__(self, driver, wait, email_id):
        self.driver = driver
        self.wait = wait
        self.email_id = email_id
        self.load_locators()

    def load_locators(self):
        try:
            with open(os.path.join("data", "locators.json"), "r") as f:
                locators = json.load(f)
            self.audit_icon = locators["audit_icon"]
            self.toast_msg = locators["toast_msg"]

        except FileNotFoundError as e:
            allure.attach(str(e),name="Locators File Missing",attachment_type=allure.attachment_type.TEXT)
            raise
        
        except json.JSONDecodeError as e:
            allure.attach(str(e),name="Invalid JSON",attachment_type=allure.attachment_type.TEXT)
            raise


    def click_audit(self):
        with allure.step("Click Audit"):
            try:
                audit_btn = self.wait.until(EC.presence_of_element_located((By.XPATH, self.audit_icon)))
                highlight_element(self.driver, audit_btn)
                audit_btn.click()
            except Exception as e:
                msg = f"Failed to click Audit Icon: {str(e)}"
                allure.attach(msg, name = "Audit Icon Error", attachment_type = allure.attachment_type.TEXT)
                raise Exception(msg)

    def click_company(self):
        with allure.step("Click Company"):
            try:
                audit_company_btn = self.wait.until(EC.presence_of_element_located((By.XPATH, "//span[text() = 'Company']")))
                highlight_element(self.driver, audit_company_btn)
                audit_company_btn.click()
            except Exception as e:
                msg = f"Failed to click Company button: {str(e)}"
                allure.attach(msg, name = 'Audit Company Error', attachment_type = allure.attachment_type.TEXT)
                raise Exception(msg)

    def new_branch(self):
        with allure.step("Click New Company"):
            try:
                new_branch_btn = self.wait.until(EC.presence_of_element_located((By.XPATH, "//button[normalize-space()='New Branch']")))
                highlight_element(self.driver, new_branch_btn)
                new_branch_btn.click()
            except Exception as e:
                msg = f"Failed to click New branch btn: {str(e)}"
                allure.attach(msg, name ="New branch button Error", attachment_type=allure.attachment_type.TEXT)
                raise Exception(msg)

    def enter_company_name(self):
        with allure.step("Enter company name"):
            try:
                company_droprdown = self.wait.until(EC.presence_of_element_located((By.XPATH, "(//button[@role='combobox'])[2]")))
                company_droprdown.click()
                time.sleep(2)
                company_file = os.path.join("latest_data", "audit_company.txt")
                with open(company_file, "r") as f:
                    created_company_name = f.read().strip()
                company_name = self.wait.until(EC.presence_of_element_located((By.XPATH, f"//div[contains(@class,'whitespace-normal') and translate(normalize-space(.), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz') = translate('{created_company_name}', 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz')]")))
                highlight_element(self.driver, company_name)
                company_name.click()
                allure.attach(company_name.text, name='Company name', attachment_type=allure.attachment_type.TEXT)
                            
            except Exception as e:
                msg = f"failed to Enter company name: {str(e)}"
                allure.attach(msg, name = "Company name Error", attachment_type=allure.attachment_type.TEXT)
                raise Exception(msg)

    def location(self):
        with allure.step("Enter Location name"):
            try:
                unique_location_name = f"Test Location {random.randint(100, 999)}"
                location_name = self.wait.until(EC.presence_of_element_located((By.XPATH, "//input[@name='branch_location']")))
                highlight_element(self.driver, location_name)
                location_name.send_keys(unique_location_name)
                expected_location = location_name.get_attribute("value").strip()
                print(f"Location name : {expected_location}")
                allure.attach(location_name.get_attribute("value"),name="Location name",attachment_type=allure.attachment_type.TEXT)
                return expected_location           
            except Exception as e:
                msg = f"failed to Enter Location name: {str(e)}"
                allure.attach(msg, name = "Location name Error", attachment_type=allure.attachment_type.TEXT)
                raise Exception(msg)

    def address_line1(self):
        with allure.step("Enter Location name"):
            try:
                unique_address_line1 = f"Test Address {random.randint(100, 999)}"
                address_line = self.wait.until(EC.presence_of_element_located((By.XPATH, "//input[@name='address_line1']")))
                highlight_element(self.driver, address_line)
                address_line.send_keys(unique_address_line1)
                allure.attach(address_line.get_attribute("value"),name="Address Line1",attachment_type=allure.attachment_type.TEXT)
            except Exception as e:
                msg = f"failed to Enter Address Line1: {str(e)}"
                allure.attach(msg, name = "Address Line1 Error", attachment_type=allure.attachment_type.TEXT)
                raise Exception(msg)

    def country_name(self):
        with allure.step("Select country name"):
            try:
                country_droprdown = self.wait.until(EC.presence_of_element_located((By.XPATH, "(//button[@role='combobox'])[3]")))
                country_droprdown.click()
                time.sleep(2)
                country_name = self.wait.until(EC.presence_of_element_located((By.XPATH, "//div[contains(@class,'whitespace-normal') and text()='India']")))
                highlight_element(self.driver, country_name)
                country_name.click()
                allure.attach(country_name.text, name='Country_name', attachment_type=allure.attachment_type.TEXT)
            except Exception as e:
                msg = f"failed to Select Country name: {str(e)}"
                allure.attach(msg, name = "Country name Error", attachment_type=allure.attachment_type.TEXT)
                raise Exception(msg)

    def pincode_number(self):
        with allure.step("Enter Pincode number"):
            try:
                pincode_number = self.wait.until(EC.presence_of_element_located((By.XPATH, "//input[@placeholder='Enter Pincode']")))
                highlight_element(self.driver, pincode_number)
                pincode_number.send_keys("400092")
                time.sleep(1)
                allure.attach(pincode_number.get_attribute("value"), name='Pincode number', attachment_type=allure.attachment_type.TEXT)
            except Exception as e:
                msg = f"failed to Enter Pincode number: {str(e)}"
                allure.attach(msg, name = "Pincode number Error", attachment_type=allure.attachment_type.TEXT)
                raise Exception(msg)

    def manager_email(self):
        with allure.step("Enter Email Id"):
            try:
                
                manager_email = self.wait.until(EC.presence_of_element_located((By.XPATH, "//input[@placeholder='Enter Email']")))
                highlight_element(self.driver, manager_email)
                manager_email.send_keys(self.email_id)
                expected_manager_email = manager_email.get_attribute("value").strip()
                print(f"Manager Email : {expected_manager_email}")
                allure.attach(manager_email.get_attribute("value"), name='Branch Manager Email', attachment_type=allure.attachment_type.TEXT)
                return expected_manager_email
            except Exception as e:
                msg = f"failed to Enter Branch Manager Email: {str(e)}"
                allure.attach(msg, name = "Branch Manager Email Error", attachment_type=allure.attachment_type.TEXT)
                raise Exception(msg)

    def manager_name(self):
        with allure.step("Enter Manager name"):
            try:
                manager_name = self.wait.until(EC.presence_of_element_located((By.XPATH, "//input[@name='manager_name']")))
                highlight_element(self.driver, manager_name)
                expected_manager_name = manager_name.get_attribute("value").strip()
                print(f"Location name : {expected_manager_name}")
                allure.attach(expected_manager_name,name="Manager Name",attachment_type=allure.attachment_type.TEXT)
                return expected_manager_name
            except Exception as e:
                msg = f"failed to Enter Address Line1: {str(e)}"
                allure.attach(msg, name = "Address Line1 Error", attachment_type=allure.attachment_type.TEXT)
                raise Exception(msg)

    def contact_number(self):
        with allure.step("Enter Contact Number"):
            try:
                contact_number = self.wait.until(EC.presence_of_element_located((By.XPATH, "//input[@placeholder='Enter Mobile No']")))
                highlight_element(self.driver, contact_number)
                expected_contact_number = contact_number.get_attribute("value").strip()
                allure.attach(expected_contact_number,name="Contact Number",attachment_type=allure.attachment_type.TEXT)
                return expected_contact_number
            except Exception as e:
                msg = f"failed to Enter Mobile Number : {str(e)}"
                allure.attach(msg, name = "Moible number Error", attachment_type=allure.attachment_type.TEXT)
                raise Exception(msg)

    def submit_button(self):
        with allure.step("Click Submit Button"):
            try:
                submit_button = self.wait.until(EC.presence_of_element_located((By.XPATH, "//button[@type='submit']")))
                highlight_element(self.driver, submit_button)
                submit_button.click()
                time.sleep(2)
            except Exception as e:
                msg = f"failed to Select Company Category: {str(e)}"
                allure.attach(msg, name = "Company Category Error", attachment_type=allure.attachment_type.TEXT)
                raise Exception(msg)

        with allure.step("Verify Toast Message"):
            try:
                toast = self.wait.until(EC.presence_of_element_located((By.XPATH, self.toast_msg)))
                highlight_element(self.driver, toast)
                toast_text = toast.text.strip()
                print(f"📢 Toast message: {toast.text.strip()}")
                allure.attach(toast_text,name="Toast Message",attachment_type=allure.attachment_type.TEXT)
            except Exception as e:
                msg = f"Toast message not found: {str(e)}"
                print(msg)
                allure.attach(str(e), name="Toast message Error", attachment_type=allure.attachment_type.TEXT)
                raise Exception(msg)

    def click_branch_action(self):
        with allure.step("Click Branch Action"):
            try:
                latest_audit_company = os.path.join("latest_data", "audit_company.txt")
                with open(latest_audit_company, "r") as f:
                    created_latest_audit_company = f.read().strip()
                branch_action = self.wait.until(EC.element_to_be_clickable((By.XPATH, f"(//tr[.//td[translate(normalize-space(), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz') =translate('{created_latest_audit_company}', 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz')]]//button[1])[2]")))
                highlight_element(self.driver, branch_action)
                self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", branch_action)
                branch_action.click()
            except Exception as e: 
                msg = f"Latest Company Not found: {str(e)}"
                print(msg)
                allure.attach(str(e), name="Verify Assign To Error", attachment_type=allure.attachment_type.TEXT ) 
                raise Exception(msg)

    def validate_branch_details(self, expected_location, expected_manager_email, expected_manager_name, expected_contact_number):
        all_matched = True
        with allure.step("Validate Branch Details"):
            try:
                
                actual_location = self.wait.until(EC.presence_of_element_located((By.XPATH, f"//td[normalize-space()='{expected_location}']")))
                highlight_element(self.driver, actual_location)
                actual_location = actual_location.text.strip()
                print(f"Expected Location     : {expected_location}")
                print(f"Actual Location      : {actual_location}")

                if expected_location.strip().lower() == actual_location.strip().lower():
                    allure.attach(
                        f"Expected : {expected_location}\n"
                        f"Actual   : {actual_location}\n",
                        name="Location - PASS",attachment_type=allure.attachment_type.TEXT)
                else:
                    all_matched = False

                    allure.attach(
                        f"Expected : {expected_location}\n"
                        f"Actual   : {actual_location}\n",
                        name="Location - FAIL",attachment_type=allure.attachment_type.TEXT)

            except Exception as e:
                all_matched = False
                allure.attach(
                    f"Expected : {expected_location}\n"
                    f"Actual   : Not Found\n",
                    name="Location - FAIL",attachment_type=allure.attachment_type.TEXT)
        with allure.step("Validate Manager Email"):
            try:
                actual_manager_email = self.wait.until(EC.presence_of_element_located((By.XPATH, f"//td[normalize-space()='{expected_manager_email}']")))
                highlight_element(self.driver, actual_manager_email)
                actual_manager_email = actual_manager_email.text.strip()
                print(f"Expected Manager Email      : {expected_manager_email}")
                print(f"Actual Manager Email   : {actual_manager_email}")

                if expected_manager_email == actual_manager_email:
                    allure.attach(
                        f"Expected : {expected_manager_email}\n"
                        f"Actual   : {actual_manager_email}\n",
                        name="Manager Email - PASS",attachment_type=allure.attachment_type.TEXT)
                else:
                    all_matched = False

                    allure.attach(
                        f"Expected : {expected_manager_email}\n"
                        f"Actual   : {actual_manager_email}\n",
                        name="Manager Email - FAIL",attachment_type=allure.attachment_type.TEXT)
            except Exception as e:
                all_matched = False
                error_msg = str(e).split("Stacktrace:")[0].strip()

                allure.attach(
                    f"Expected : {expected_manager_email}\n"
                    f"Actual   : Not Found\n",
                    name="Manager Email - FAIL",attachment_type=allure.attachment_type.TEXT)

        with allure.step("Validate Manager Name"):
            try:
                actual_manager_name = self.wait.until(EC.presence_of_element_located((By.XPATH, f"//tr[.//td[normalize-space()='{expected_manager_name}']]//td[3]")))
                highlight_element(self.driver, actual_manager_name)
                actual_manager_name = actual_manager_name.text.strip()
                print(f"Expected Manager Name : {expected_manager_name}")
                print(f"Actual Manager Name  : {actual_manager_name}")

                if expected_manager_name == actual_manager_name:
                    allure.attach(
                        f"Expected : {expected_manager_name}\n"
                        f"Actual   : {actual_manager_name}\n",
                        name="Manager Name - PASS",attachment_type=allure.attachment_type.TEXT)
                else:
                    all_matched = False

                    allure.attach(
                        f"Expected : {expected_manager_name}\n"
                        f"Actual   : {actual_manager_name}\n",
                        name="Manager Name - FAIL",attachment_type=allure.attachment_type.TEXT)

            except Exception as e:
                all_matched = False

                error_msg = str(e).split("Stacktrace:")[0].strip()

                allure.attach(
                    f"Expected : {expected_manager_name}\n"
                    f"Actual   : Not Found\n",
                                    name="Manager Name - FAIL",attachment_type=allure.attachment_type.TEXT)

        with allure.step("Validate Contact number"):
            try:
                actual_contact_number = self.wait.until(EC.presence_of_element_located((By.XPATH, f"//tr[.//td[normalize-space()='{expected_contact_number}']]//td[4]")))
                highlight_element(self.driver, actual_contact_number)
                actual_contact_number_text = actual_contact_number.text.strip()
                print(f"Expected Contact Number   : {expected_contact_number}")
                print(f"Actual Contact Number     : {actual_contact_number_text}")   

                if expected_contact_number == actual_contact_number_text:
                    allure.attach(
                        f"Expected : {expected_contact_number}\n"
                        f"Actual   : {actual_contact_number_text}\n",
                        name="Contact Number - PASS",attachment_type=allure.attachment_type.TEXT)
                else:
                    all_matched = False

                    allure.attach(
                        f"Expected : {expected_contact_number}\n"
                        f"Actual   : {actual_contact_number_text}\n",
                        name="Contact Number - FAIL",attachment_type=allure.attachment_type.TEXT)

            except Exception as e:
                all_matched = False

                error_msg = str(e).split("Stacktrace:")[0].strip()

                allure.attach(
                    f"Expected : {expected_contact_number}\n"
                    f"Actual   : Not Found\n",
                    name="Contact Number - FAIL",attachment_type=allure.attachment_type.TEXT)
       
        with allure.step("Final Assignment Validation"):
        
            if all_matched:
                allure.attach(
                    "All Assignment Details Matched Successfully",
                    name="FINAL RESULT - PASS",
                    attachment_type=allure.attachment_type.TEXT
                )
            else:
                allure.attach(
                    "Failed",
                    name="FINAL RESULT - FAIL",
                    attachment_type=allure.attachment_type.TEXT
                )

        assert all_matched, "Assignment validation failed"
    
        
   
    def audit_branch(self):
        self.click_audit()
        self.click_company()
        self.new_branch()
        self.enter_company_name()
        expected_location = self.location()
        self.address_line1()
        self.country_name()
        self.pincode_number()
        expected_manager_email = self.manager_email()
        expected_manager_name = self.manager_name()
        self.manager_name()
        expected_contact_number = self.contact_number()
        self.contact_number()
        self.submit_button()
        self.click_branch_action()
        self.validate_branch_details(expected_location, expected_manager_email, expected_manager_name, expected_contact_number)

        return True

            
