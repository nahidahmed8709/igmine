import os, time, random, string, json
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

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
    
    # Setup browser with explicit ChromeDriver path
    options = Options()
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--disable-gpu')
    options.add_argument('--headless')  # Run in background
    
    try:
        # Method 1: Try system ChromeDriver
        try:
            service = Service('/data/data/com.termux/files/usr/bin/chromedriver')
            driver = webdriver.Chrome(service=service, options=options)
        except:
            # Method 2: Try chromium-driver
            try:
                service = Service('/data/data/com.termux/files/usr/bin/chromium-driver')
                driver = webdriver.Chrome(service=service, options=options)
            except:
                # Method 3: Try default
                driver = webdriver.Chrome(options=options)
        
        print("🌐 Browser started successfully")
        
        # Go to Instagram
        driver.get("https://www.instagram.com/accounts/emailsignup/")
        time.sleep(5)
        
        # Fill form
        print("📝 Filling form...")
        driver.find_element(By.NAME, "emailOrPhone").send_keys(email)
        time.sleep(1)
        driver.find_element(By.NAME, "fullName").send_keys(name)
        time.sleep(1)
        driver.find_element(By.NAME, "username").send_keys(username)
        time.sleep(1)
        driver.find_element(By.NAME, "password").send_keys(password)
        time.sleep(2)
        
        # Submit
        print("📤 Submitting...")
        driver.find_element(By.XPATH, "//button[text()='Sign up']").click()
        time.sleep(5)
        
        # Check for OTP
        if "confirm" in driver.current_url or "verify" in driver.current_url:
            print("🔐 OTP required!")
            otp = input("Enter 6-digit OTP: ").strip()
            
            try:
                driver.find_element(By.NAME, "verificationCode").send_keys(otp)
                time.sleep(2)
                driver.find_element(By.XPATH, "//button[text()='Next']").click()
                time.sleep(5)
            except:
                print("⚠️  Enter OTP manually in browser")
                input("Press Enter when done...")
        
        # Check success
        if "instagram.com" in driver.current_url and "accounts" not in driver.current_url:
            print("🎉 Account created successfully!")
            save_account(email, username, password, name)
        else:
            print("❌ Account creation failed")
            print(f"Current URL: {driver.current_url}")
        
        driver.quit()
        
    except Exception as e:
        print(f"❌ Error: {e}")
        print("\n🔧 Try these fixes:")
        print("1. pkg install chromium chromium-driver -y")
        print("2. pip install --upgrade selenium")
        print("3. Restart Termux and try again")

if __name__ == "__main__":
    create_account()
