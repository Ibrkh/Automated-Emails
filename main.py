import csv
import smtplib
import os
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
from typing import List
import time
import random

# Email Configuration - UPDATE THESE VALUES
SMTP_SERVER = "smtp.gmail.com"  # For Gmail. Use "smtp-mail.outlook.com" for Outlook
SMTP_PORT = 587
YOUR_EMAIL = "ibrahimkhaan133@gmail.com"  # Your email address
YOUR_PASSWORD = "app_password"  # Use App Password for Gmail 
YOUR_NAME = "Ahmed Ibrahim Khan"

# Rate Limiting Configuration
DELAY_BETWEEN_EMAILS = 10  # Seconds to wait between emails
MAX_RETRIES = 3  # Maximum number of retry attempts
RETRY_DELAY_BASE = 5  # Base delay for exponential backoff (seconds)
RANDOM_DELAY_RANGE = (2, 5)  # Random delay range to add (seconds) for natural behavior

def create_email_body() -> str:
    """Create the HTML email body with cover letter, experience, skills, and education"""
    html_body = f"""
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
</head>
<body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
    <p>Dear Hiring Manager,</p>
    
    <p>I hope this email finds you well. I am writing to express my interest in AI/ML Engineering and Software Developer opportunities within your organization.</p>
    
    <h3>Introduction</h3>
    <p>I am an AI enthusiast with hands-on experience in building real-world intelligent systems, optimizing model performance, and deploying scalable AI/ML pipelines. 
    As a results-driven engineer with over 5 years of experience designing, developing, and deploying production-grade AI, machine learning, and software systems across 
    multiple domains, including computer vision, perception systems, data analytics and automation. I have a proven ability to take systems from concept to deployment, 
    operating at the intersection of AI research and real-world engineering. My expertise lies in Python, TensorFlow, PyTorch, MLOps, cross-platform model deployment.</p>

    <h3>Education</h3>
    <p><strong>Bachelor's in Computer Science</strong> | FAST National University of Computer and Emerging Sciences<br></p>
    <p><i>Major Courses: Programming Fundamentals, OOP, Data Structures, Algorithms, Database Systems, Software Design, Web Programming, Machine Learning, Artificial Intelligence, DevOps, 
    Cloud Computing, Parallel and Distributed Computing, Distributed-Data Engineering</i></p>


    <h3>Professional Experience</h3>
    <p><strong>Perception Software Engineer</strong> | Software Motion Engineering Services <i>(December 2024 - Present)</i></p>
    <ul>
        <li>Developed real-time perception models using ROS2 Framework and integrated various motion control sensors</li>
        <li>Acquired training data from integrated motion sensors (LiDAR, Radar, RGB, semantic, and depth-cameras)</li>
        <li>Integrated data using Fusion Techniques, filtering noise and errors, obtaining 40-50% more accurate results</li>
        <li>Optimized perception modules achieving &lt;40ms Latency by implementing performance monitoring systems</li>
        <li>Hands-on experience with ARM-x86 Architecture for efficient cross-platform robotic model development</li>
        <li>Containerized perception models on Docker for smooth deployments and CI/CD pipeline integrations</li>
    </ul>
    
    <p><strong>AI Product Engineer</strong> | Synapsify Technologies <i>(November 2023 - December 2024)</i></p>
    <ul>
        <li>Gathered datasets using Web-Scraping and applied Data Augmentation techniques</li>
        <li>Trained and fine-tuned Object Detection models for crop defect detection, autonomous vehicles, and face recognition systems</li>
        <li>Built automated Python pipelines for Synthetic dataset creation with preprocessing, validation, and versioning</li>
        <li>Conducted deep-tech research on Large Language Models (LLMs) and fine-tuning strategies using synthetic datasets</li>
        <li>Enhanced model accuracy by 27% by training on artificially generated Synthetic datasets with class specification</li>
        <li>Achieved 93% mAP by benchmarking models in real-world environments</li>
    </ul>
    
    <p><strong>Technical Data Analyst</strong> | Reyada Medical Facilities <i>(June 2023 - November 2023)</i></p>
    <ul>
        <li>Establish communication bridge between project engineers and the operational team for defining the project scope</li>
        <li>Designed real-time dashboard analytics using Power BI to visualize the project metrics and KPIs for progress tracking</li>
        <li>Identifying the potential bottlenecks in operations and improving 18% efficiency in resource allocation for the project</li>
        <li>Delivered tooling analytics for monitoring operations and gathering actionable insights that improved efficiency by 24%</li>
    </ul>

    <h3>Key Technologies & Tools</h3>
    <ul>
        <li><strong>Programming Languages:</strong> C/C++, Java, Go Language, Python, Typescript, JavaScript</li>
        <li><strong>Web Development:</strong> HTML, CSS, JavaScript, React, Angular, Vue.js, Node.js, Express.js</li>
        <li><strong>Frameworks & Libraries:</strong> TensorFlow, Keras, PyTorch, OpenCV, ROS2 Framework, x-86 Architecture, Docker, Kubernetes</li>
        <li><strong>AI/ML Operations:</strong> Cross-Platform Model Development, AI/ML Model Deployment, CI/CD pipelines, Docker containerization</li>
        <li><strong>Data Engineering:</strong> Web-Scraping, Data Augmentation, Synthetic Dataset Generation</li>
        <li><strong>Computer Vision:</strong> Object Detection (YOLO), Face Recognition, Semantic Segmentation</li>
        <li><strong>Tools:</strong> Google Colab, Jupyter Notebook, PyCharm, IntelliJ IDEA, Eclipse, Visual Studio</li>
        <li><strong>Cloud:</strong> Microsoft Azure (AZ-900 Certified)</li>
        <li><strong>Version Control:</strong> Git, GitHub, CI/CD pipelines</li>
        <li><strong>Database Systems:</strong> MySQL, PostgreSQL, MongoDB</li>
        <li><strong>Operating Systems:</strong> Ubuntu-Linux, Windows</li>
    </ul>
        
    <h3>Certifications & Achievements</h3>
    <ul>
        <li>Microsoft Azure - Cloud Fundamentals (AZ-900)</li>
        <li>Foundational Sciences and Technology - Software Developer</li>
        <li>Certified Software Developer - FAST-NUCES</li>
    </ul>
    
    <p>I am eager to contribute to your team and would welcome the chance to discuss how my skills and experience align with your organization's needs. Please find my detailed resume attached for your review.</p>
    
    <p>Thank you for considering my application. I look forward to hearing from you.</p>
    
    <p>Best regards,<br>
    {YOUR_NAME}<br>
    Email Address: <a href="mailto:ibrahimkhaan133@gmail.com">ibrahimkhaan133@gmail.com</a><br>
    LinkedIn Profile: <a href="https://www.linkedin.com/in/ibkhan25">Ahmed Ibrahim Khan</a><br>
    Phone Number: +971-551933583<br>
    Location: Dubai | Abu Dhabi, United Arab Emirates</p>
</body>
</html>
"""
    
    return html_body

def read_emails_from_csv(csv_file: str) -> List[str]:
    """Read email addresses from CSV file"""
    emails = []
    try:
        with open(csv_file, 'r', encoding='utf-8') as file:
            reader = csv.reader(file)
            for row in reader:
                email = row[0].strip() if row else ""
                if email and "@" in email:  # Basic email validation
                    emails.append(email)
    except FileNotFoundError:
        print(f"Error: {csv_file} not found!")
    except Exception as e:
        print(f"Error reading CSV file: {e}")
    return emails

def send_email_with_retry(to_email: str, subject: str, html_body: str, 
                          attachment_path: str,
                          smtp_server: str, smtp_port: int, from_email: str, password: str) -> bool:
    """Send email with attachment and retry logic"""
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            # Create message
            msg = MIMEMultipart()
            msg['From'] = from_email
            msg['To'] = to_email
            msg['Subject'] = subject
            
            # Add HTML body
            msg.attach(MIMEText(html_body, 'html'))
            
            # Attach resume PDF
            if os.path.exists(attachment_path):
                with open(attachment_path, "rb") as attachment:
                    part = MIMEBase('application', 'octet-stream')
                    part.set_payload(attachment.read())
                
                encoders.encode_base64(part)
                part.add_header(
                    'Content-Disposition',
                    f'attachment; filename= {os.path.basename(attachment_path)}'
                )
                msg.attach(part)
            else:
                print(f"Warning: Resume file not found at {attachment_path}")
            
            # Create SMTP session
            server = smtplib.SMTP(smtp_server, smtp_port)
            server.starttls()  # Enable security
            server.login(from_email, password)
            
            # Send email
            text = msg.as_string()
            server.sendmail(from_email, to_email, text)
            server.quit()
            
            return True
            
        except smtplib.SMTPAuthenticationError:
            print(f"Error: Authentication failed. Check your email and password/app password.")
            return False
        except smtplib.SMTPRecipientsRefused:
            print(f"Error: Recipient email address refused: {to_email}")
            return False
        except smtplib.SMTPServerDisconnected:
            print(f"Error: Server disconnected. Attempt {attempt}/{MAX_RETRIES}")
            if attempt < MAX_RETRIES:
                delay = RETRY_DELAY_BASE * (2 ** (attempt - 1))  # Exponential backoff
                print(f"Retrying in {delay} seconds...")
                time.sleep(delay)
                continue
            return False
        except smtplib.SMTPException as e:
            print(f"SMTP Error sending email to {to_email} (Attempt {attempt}/{MAX_RETRIES}): {e}")
            if attempt < MAX_RETRIES:
                delay = RETRY_DELAY_BASE * (2 ** (attempt - 1))  # Exponential backoff
                print(f"Retrying in {delay} seconds...")
                time.sleep(delay)
                continue
            return False
        except Exception as e:
            print(f"Unexpected error sending email to {to_email} (Attempt {attempt}/{MAX_RETRIES}): {e}")
            if attempt < MAX_RETRIES:
                delay = RETRY_DELAY_BASE * (2 ** (attempt - 1))  # Exponential backoff
                print(f"Retrying in {delay} seconds...")
                time.sleep(delay)
                continue
            return False
    
    return False

def main():
    """Main function to send emails to all recipients"""
    # Configuration
    csv_file = "emails.csv"
    resume_path = "Resume - AI Engineer.pdf"
    email_subject = "AI/ML Engineer - Job Application"
    
    # Validate configuration
    if YOUR_EMAIL == "your_email@gmail.com" or YOUR_PASSWORD == "your_app_password":
        print("=" * 60)
        print("ERROR: Please update YOUR_EMAIL and YOUR_PASSWORD in the script!")
        print("=" * 60)
        print("\nFor Gmail:")
        print("1. Enable 2-Step Verification")
        print("2. Generate an App Password: https://myaccount.google.com/apppasswords")
        print("3. Use the App Password (not your regular password)")
        print("\nFor Outlook:")
        print("1. Use your regular password or enable App Password")
        print("2. Update SMTP_SERVER to 'smtp-mail.outlook.com'")
        return
    
    # Validate resume file exists
    if not os.path.exists(resume_path):
        print(f"ERROR: Resume file not found at {resume_path}")
        return
    
    # Read emails from CSV
    print("Reading email addresses from CSV...")
    emails = read_emails_from_csv(csv_file)
    
    if not emails:
        print("No valid email addresses found in CSV file.")
        return
    
    print(f"Found {len(emails)} email addresses.")
    
    # Confirm before sending
    print("\n" + "=" * 60)
    print(f"Ready to send emails to {len(emails)} recipients")
    print(f"From: {YOUR_EMAIL}")
    print(f"Subject: {email_subject}")
    print(f"Resume: {resume_path}")
    print(f"Delay between emails: {DELAY_BETWEEN_EMAILS} seconds")
    print(f"Max retries per email: {MAX_RETRIES}")
    print("=" * 60)
    
    confirmation = input("\nDo you want to proceed? (yes/no): ").strip().lower()
    if confirmation not in ['yes', 'y']:
        print("Email sending cancelled.")
        return
    
    # Send emails
    print("\nSending emails...")
    print(f"Delay between emails: {DELAY_BETWEEN_EMAILS} seconds\n")
    
    successful = 0
    failed = 0
    
    for i, email in enumerate(emails, 1):
        # Create email body
        html_body = create_email_body()
        
        print(f"[{i}/{len(emails)}] Sending to {email}...", end=" ")
        
        if send_email_with_retry(
            to_email=email,
            subject=email_subject,
            html_body=html_body,
            attachment_path=resume_path,
            smtp_server=SMTP_SERVER,
            smtp_port=SMTP_PORT,
            from_email=YOUR_EMAIL,
            password=YOUR_PASSWORD
        ):
            print("✓ Success")
            successful += 1
        else:
            print("✗ Failed")
            failed += 1
        
        # Add delay to avoid rate limiting (with random variation)
        if i < len(emails):
            delay = DELAY_BETWEEN_EMAILS + random.uniform(*RANDOM_DELAY_RANGE)
            print(f"  Waiting {delay:.1f} seconds before next email...\n")
            time.sleep(delay)
    
    # Summary
    print("\n" + "=" * 60)
    print("EMAIL SENDING SUMMARY")
    print("=" * 60)
    print(f"Total emails: {len(emails)}")
    print(f"Successful: {successful}")
    print(f"Failed: {failed}")
    print("=" * 60)

if __name__ == "__main__":
    main()
