import os, time, random, string, json
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.common.exceptions import WebDriverException

def random_name():
    names = ["John Smith", "Emma Wilson", "Mike Johnson", "Sarah Davis", "Chris Brown", 
             "Lisa Anderson", "Tom Miller", "Anna Taylor", "David Jones", "Kate White"]
    return random.choice(names)

def random_username(name):
    name_part = name.lower().replace(' ', '')
    return f"{name_part}{random.randint(100, 999)}"

def random_password():
    chars = string.ascii_letters + string.digits + "!@#$%"
    return ''.join(random.choices(chars, k=12))

def save_account(email, username, password, name):
    with open("accounts.txt", "a") as f:
        f.write(f"Email: {email}\n")
        f.write(f"Username: {username}\n")
        f.write(f"Password: {password}\n")
        f.write(f"Name: {name}\n")
        f.write(f"Created: {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("="*40 + "\n\n")
    print(f"✅ Saved to accounts.txt")

def setup_driver():
    """Setup Chrome driver with multiple fallback methods"""
    print("🔧 Setting up browser...")
    
    # Chrome options
    options = Options()
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--disable-gpu')
    options.add_argument('--disable-extensions')
    options.add_argument('--disable-notifications')
    options.add_argument('--disable-infobars')
    options.add_argument('--disable-web-security')
    options.add_argument('--allow-running-insecure-content')
    options.add_argument('--disable-features=VizDisplayCompositor')
    
    # Try different driver paths
    driver_paths = [
        '/data/data/com.termux/files/usr/bin/chromedriver',
        '/data/data/com.termux/files/usr/bin/chromium-driver',
        '/usr/bin/chromedriver',
        '/usr/bin/chromium-driver'
    ]
    
    for path in driver_paths:
        try:
            if os.path.exists(path):
                print(f"📂 Trying driver: {path}")
                service = Service(path)
                driver = webdriver.Chrome(service=service, options=options)
                print("✅ Browser started successfully!")
                return driver
        except Exception as e:
            print(f"❌ Failed with {path}: {e}")
            continue
    
    # Try without service (fallback)
    try:
        print("🔄 Trying default driver...")
        driver = webdriver.Chrome(options=options)
        print("✅ Browser started with default driver!")
        return driver
    except Exception as e:
        print(f"❌ All methods failed: {e}")
        return None

def create_account():
    print("🚀 Instagram Account Creator")
    print("-" * 30)
    
    # Get email from user
    email = input("Enter email: ").strip()
    if "@" not in email:
        print("❌ Invalid email!")
        return
    
    # Generate account details
    name = random_name()
    username = random_username(name)
    password = random_password()
    
    print(f"\nGenerated Details:")
    print(f"📧 Email: {email}")
    print(f"👤 Name: {name}")
    print(f"🔑 Username: {username}")
    print(f"🔒 Password: {password}")
    print()
    
    # Setup driver
    driver = setup_driver()
    if not driver:
        print("\n❌ Could not start browser. Please run these commands:")
        print("pkg install chromium chromium-driver -y")
        print("pip install --upgrade selenium")
        print("Then restart Termux and try again.")
        return
    
    try:
        # Go to Instagram
        print("🌐 Opening Instagram...")
        driver.get("https://www.instagram.com/accounts/emailsignup/")
        time.sleep(5)
        
        # Check if page loaded
        if "instagram" not in driver.title.lower():
            print("❌ Failed to load Instagram page")
            return
        
        # Fill form
        print("📝 Filling form...")
        
        # Wait for form elements
        time.sleep(3)
        
        # Email field
        try:
            email_field = driver.find_element(By.NAME, "emailOrPhone")
            email_field.send_keys(email)
            time.sleep(1)
        except:
            print("❌ Could not find email field")
            return
        
        # Name field
        try:
            name_field = driver.find_element(By.NAME, "fullName")
            name_field.send_keys(name)
            time.sleep(1)
        except:
            print("❌ Could not find name field")
            return
        
        # Username field
        try:
            username_field = driver.find_element(By.NAME, "username")
            username_field.send_keys(username)
            time.sleep(1)
        except:
            print("❌ Could not find username field")
            return
        
        # Password field
        try:
            password_field = driver.find_element(By.NAME, "password")
            password_field.send_keys(password)
            time.sleep(2)
        except:
            print("❌ Could not find password field")
            return
        
        # Submit form
        print("📤 Submitting...")
        try:
            submit_btn = driver.find_element(By.XPATH, "//button[text()='Sign up']")
            submit_btn.click()
        except:
            try:
                submit_btn = driver.find_element(By.XPATH, "//button[@type='submit']")
                submit_btn.click()
            except:
                print("❌ Could not find submit button")
                return
        
        time.sleep(5)
        
        # Check for OTP
        current_url = driver.current_url
        print(f"📍 Current URL: {current_url}")
        
        if "confirm" in current_url or "verify" in current_url:
            print("🔐 OTP required!")
            otp = input("Enter 6-digit OTP: ").strip()
            
            try:
                otp_field = driver.find_element(By.NAME, "verificationCode")
                otp_field.send_keys(otp)
                time.sleep(2)
                
                try:
                    next_btn = driver.find_element(By.XPATH, "//button[text()='Next']")
                    next_btn.click()
                except:
                    try:
                        verify_btn = driver.find_element(By.XPATH, "//button[text()='Verify']")
                        verify_btn.click()
                    except:
                        pass
                
                time.sleep(5)
            except:
                print("⚠️  Could not find OTP field. Please enter manually in browser.")
                input("Press Enter when done...")
        
        # Check final status
        final_url = driver.current_url
        print(f"📍 Final URL: {final_url}")
        
        if "instagram.com" in final_url and "accounts" not in final_url:
            print("🎉 Account created successfully!")
            save_account(email, username, password, name)
        else:
            print("❌ Account creation may have failed")
            print("Check the browser window for any errors")
            input("Press Enter to continue...")
        
    except Exception as e:
        print(f"❌ Error during account creation: {e}")
    
    finally:
        try:
            driver.quit()
            print("🔚 Browser closed")
        except:
            pass

if __name__ == "__main__":
    create_account()
