# Automated Job Application Email Sender

A Python script that automates sending personalized job application emails to multiple recipients with HTML formatting, resume attachments, rate limiting, and retry logic.

## Features

- 📧 **HTML Email Formatting**: Professional HTML-formatted emails with your profile, experience, and skills
- 📎 **Resume Attachment**: Automatically attaches your resume PDF to each email
- ⏱️ **Rate Limiting**: Configurable delays between emails to prevent spam detection
- 🔄 **Retry Logic**: Automatic retry with exponential backoff for failed emails
- 📊 **Progress Tracking**: Real-time progress display with success/failure status
- 🔒 **SMTP Authentication**: Secure email sending using Gmail SMTP with App Passwords
- 📝 **CSV Input**: Simple CSV file format for managing recipient email addresses

## Prerequisites

- Python 3.6 or higher
- Gmail account with 2-Step Verification enabled
- Gmail App Password (not your regular password)
- `emails.csv` file with recipient email addresses
- Resume PDF file

## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/automated-emails.git
   cd automated-emails
   ```

2. **No additional dependencies required!** This script uses only Python standard library modules.

## Configuration

1. **Update email settings in `main.py`:**
   ```python
   SMTP_SERVER = "smtp.gmail.com"
   SMTP_PORT = 587
   YOUR_EMAIL = "your_email@gmail.com"  # Your Gmail address
   YOUR_PASSWORD = "your_app_password"   # Gmail App Password (not regular password)
   YOUR_NAME = "Your Name"
   ```

2. **Generate Gmail App Password:**
   - Go to [Google Account Settings](https://myaccount.google.com/)
   - Enable 2-Step Verification
   - Generate an App Password: [App Passwords](https://myaccount.google.com/apppasswords)
   - Use the 16-character App Password (not your regular Gmail password)

3. **Prepare your files:**
   - Create `emails.csv` with one email address per line:
     ```
     company1@example.com
     company2@example.com
     company3@example.com
     ```
   - Place your resume PDF in the project directory (update filename in `main.py` if needed)

4. **Customize email content:**
   - Edit the `create_email_body()` function in `main.py` to customize your email template
   - Update the resume filename in the `main()` function

## Usage

### Step 1: Test with a Single Email (Recommended)

Before sending to all recipients, test with your own email:

1. Create `test_emails.csv` with your email:
   ```
   your_email@gmail.com
   ```

2. Temporarily modify `main.py`:
   ```python
   csv_file = "test_emails.csv"  # Change from "emails.csv"
   ```

3. Run the script:
   ```bash
   python main.py
   ```

4. Check your inbox to verify formatting and attachment

5. Revert the change back to `csv_file = "emails.csv"`

### Step 2: Run the Full Campaign

1. **Run the script:**
   ```bash
   python main.py
   ```

2. **Review the summary:**
   ```
   Reading email addresses from CSV...
   Found 45 email addresses.
   
   ============================================================
   Ready to send emails to 45 recipients
   From: your_email@gmail.com
   Subject: AI/ML Engineer - Job Application
   Resume: Resume.pdf
   Delay between emails: 10 seconds
   Max retries per email: 3
   ============================================================
   
   Do you want to proceed? (yes/no):
   ```

3. **Type `yes` and press Enter** to start sending

4. **Monitor progress:**
   ```
   [1/45] Sending to company1@example.com... ✓ Success
     Waiting 12.3 seconds before next email...
   
   [2/45] Sending to company2@example.com... ✓ Success
     Waiting 11.7 seconds before next email...
   ```

5. **Review results:**
   ```
   ============================================================
   EMAIL SENDING SUMMARY
   ============================================================
   Total emails: 45
   Successful: 43
   Failed: 2
   ============================================================
   ```

## Configuration Options

### Rate Limiting Settings

Adjust these in `main.py` to control sending behavior:

```python
DELAY_BETWEEN_EMAILS = 10  # Seconds to wait between emails
MAX_RETRIES = 3            # Maximum retry attempts per email
RETRY_DELAY_BASE = 5       # Base delay for exponential backoff
RANDOM_DELAY_RANGE = (2, 5)  # Random delay variation (seconds)
```

**Recommendations:**
- Keep `DELAY_BETWEEN_EMAILS` at 10+ seconds to avoid rate limiting
- Don't reduce delays below 10 seconds
- For large campaigns (100+ emails), consider splitting into batches

## Troubleshooting

### Authentication Failed
- **Issue:** "Authentication failed" error
- **Solution:** 
  - Verify your Gmail App Password is correct (16 characters, no spaces)
  - Ensure 2-Step Verification is enabled
  - Generate a new App Password if needed

### Resume File Not Found
- **Issue:** "Resume file not found" warning
- **Solution:**
  - Ensure your resume PDF is in the same directory as `main.py`
  - Check the filename matches exactly (case-sensitive)
  - Update the `resume_path` variable in `main()` function

### No Valid Email Addresses
- **Issue:** "No valid email addresses found"
- **Solution:**
  - Check `emails.csv` format (one email per line, no headers)
  - Ensure emails contain "@" symbol
  - Remove empty lines

### Gmail Rate Limiting
- **Issue:** Emails being blocked or delayed
- **Solution:**
  - Gmail free accounts limit: ~500 emails/day
  - For large campaigns, split into batches
  - Consider using a professional email service for bulk sending

### Emails Going to Spam
- **Issue:** Recipients not receiving emails
- **Solution:**
  - This is normal for bulk automated emails
  - Recipients may need to check spam folders
  - Consider personalizing subject lines per company
  - Avoid using spam trigger words in subject/body

## Best Practices

1. ✅ **Always test first** with 1-2 emails before bulk sending
2. ✅ **Respect rate limits** - don't reduce delays below 10 seconds
3. ✅ **Monitor progress** - keep terminal open during execution
4. ✅ **Follow up** - wait 24-48 hours, then follow up with non-responders
5. ✅ **Keep records** - track which companies you've contacted
6. ✅ **Personalize when possible** - customize subject lines or content per company

## Time Estimates

For **N emails**:
- **Delay per email:** 10-15 seconds (with random variation)
- **Total time:** ~(N × 12) seconds
- **Example:** 45 emails ≈ 8-12 minutes
- **With retries:** May take longer if some emails fail

## File Structure

```
automated-emails/
├── main.py              # Main script
├── emails.csv          # Recipient email addresses (one per line)
├── Resume.pdf          # Your resume (or custom filename)
├── README.md           # This file
└── .gitignore          # Git ignore file (recommended)
```

## Security Notes

⚠️ **Important:** Never commit sensitive information to GitHub!

1. **Add to `.gitignore`:**
   ```
   emails.csv
   *.pdf
   email_tracking.json
   test_emails.csv
   ```

2. **Use environment variables** (optional):
   - Consider using environment variables for email credentials
   - Or use a config file that's in `.gitignore`

3. **Protect your App Password:**
   - Never share your Gmail App Password
   - Regenerate it if accidentally exposed

## Customization

### Customize Email Template

Edit the `create_email_body()` function in `main.py` to:
- Update your professional experience
- Modify skills and technologies
- Change email formatting and styling
- Add/remove sections

### Support Other Email Providers

To use Outlook or other providers, update in `main.py`:

```python
SMTP_SERVER = "smtp-mail.outlook.com"  # For Outlook
SMTP_PORT = 587
# Use your Outlook email and password
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is open source and available under the [MIT License](LICENSE).

## Disclaimer

- Use this script responsibly and in compliance with email marketing laws (CAN-SPAM Act, GDPR, etc.)
- Always test before sending bulk emails
- Respect recipient privacy and unsubscribe requests
- This tool is for legitimate job applications only

## Support

If you encounter any issues or have questions:
1. Check the [Troubleshooting](#troubleshooting) section
2. Review the code comments in `main.py`
3. Open an issue on GitHub

---

**Made with ❤️ for job seekers**
