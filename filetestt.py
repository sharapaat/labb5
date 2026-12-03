
import re

fin = open('mailbox.txt', 'r', encoding='utf-8')
text = fin.read()
fin.close()

emails = re.split(r'(?m)(?=^From \S+ )', text)
emails = [email for email in emails if email.strip()]

fout = open('output.txt', 'w', encoding='utf-8')


def save_list(title, values):
    fout.write('\n' + title + '\n')
    values = sorted(set(values))
    for value in values:
        fout.write(str(value) + '\n')


# 1. Sender account names
name_list = []

for line in text.splitlines():
    if line.startswith('From:'):
        if '@' in line:
            name = line.split('@')[0].split()[1]
            if name not in name_list:
                name_list.append(name)

save_list('1. Sender account names:', name_list)


# 2. Revision numbers
revision_list = []

for line in text.splitlines():
    if line.startswith('Details:') and 'rev=' in line:
        revision = line.split('rev=')[1].strip()
        if revision not in revision_list:
            revision_list.append(revision)

save_list('2. Revision numbers:', revision_list)


# 3. Number of lines in each email
fout.write('\n3. Lines in each email:\n')

for i in range(len(emails)):
    fout.write('Email ' + str(i + 1) + ': '
               + str(len(emails[i].splitlines())) + '\n')


# 4. Sender domains
domain_list = []

for line in text.splitlines():
    if line.startswith('From:') and '@' in line:
        domain = line.split('@')[1].split()[0].lower()
        if domain not in domain_list:
            domain_list.append(domain)

save_list('4. Sender domains:', domain_list)


# 5. DSPAM confidence scores
confidence_list = []

for line in text.splitlines():
    if line.startswith('X-DSPAM-Confidence:'):
        score = line.split(':')[1].strip()
        if score not in confidence_list:
            confidence_list.append(score)

save_list('5. DSPAM confidence scores:', confidence_list)


# 6. Number of Log lines in each email
fout.write('\n6. Log lines in each email:\n')

for i in range(len(emails)):
    log_count = 0
    inside_log = False

    for line in emails[i].splitlines():
        if line.startswith('Log:'):
            inside_log = True
            log_count += 1
        elif line.startswith('This automatic notification'):
            inside_log = False
        elif inside_log:
            log_count += 1

    fout.write('Email ' + str(i + 1) + ': '
               + str(log_count) + '\n')


# 7. Sent dates
date_list = []

for line in text.splitlines():
    if line.startswith('Date:'):
        match = re.search(
            r'(\d{1,2}) ([A-Za-z]{3}) (\d{4})', line
        )
        if match:
            day, month, year = match.groups()
            date = month + ' ' + str(int(day)) + ', ' + year
            if date not in date_list:
                date_list.append(date)

save_list('7. Sent dates:', date_list)


# 8. ESMTP IDs
esmtp_list = re.findall(
    r'ESMTP id\s+([A-Za-z0-9]+)', text, re.I
)

save_list('8. ESMTP IDs:', esmtp_list)


# 9. IP addresses in Received lines
ip_list = []

for line in text.splitlines():
    if line.startswith('Received:') or line.startswith(' '):
        ips = re.findall(
            r'\b(?:\d{1,3}\.){3}\d{1,3}\b', line
        )
        for ip in ips:
            if ip not in ip_list:
                ip_list.append(ip)

save_list('9. IP addresses:', ip_list)


# 10. Lines containing gradebook in each email
fout.write('\n10. Lines containing gradebook:\n')

for i in range(len(emails)):
    count = 0
    for line in emails[i].splitlines():
        if 'gradebook' in line.lower():
            count += 1

    fout.write('Email ' + str(i + 1) + ': '
               + str(count) + '\n')


# 11. Cyrus versions
cyrus_list = re.findall(
    r'Cyrus\s+(v[\d.]+)', text, re.I
)

save_list('11. Cyrus versions:', cyrus_list)


# 12. SMTP IDs
smtp_list = re.findall(
    r'with SMTP ID\s+([A-Za-z0-9]+)', text, re.I
)

save_list('12. SMTP IDs:', smtp_list)


# 13. Message-ID values
message_list = []

for line in text.splitlines():
    if line.startswith('Message-ID:'):
        message = line.split(':', 1)[1].strip()
        message = message.strip('<>').split('@')[0]
        if message not in message_list:
            message_list.append(message)

save_list('13. Message-IDs:', message_list)


# 14. Recipient domains
recipient_domain_list = []

for line in text.splitlines():
    if line.startswith('To:'):
        addresses = re.findall(
            r'[\w.+%-]+@[\w.-]+\.[A-Za-z]{2,}', line
        )
        for address in addresses:
            domain = address.split('@')[1].lower()
            if domain not in recipient_domain_list:
                recipient_domain_list.append(domain)

save_list('14. Recipient domains:', recipient_domain_list)


# 15. Lines containing java in each email
fout.write('\n15. Lines containing java:\n')

for i in range(len(emails)):
    count = 0
    for line in emails[i].splitlines():
        if 'java' in line.lower():
            count += 1

    fout.write('Email ' + str(i + 1) + ': '
               + str(count) + '\n')


# 16. Time values
time_list = re.findall(
    r'\b\d{2}:\d{2}:\d{2}\b', text
)

save_list('16. Time values:', time_list)


# 17. Recipient account names
recipient_list = []

for line in text.splitlines():
    if line.startswith('To:'):
        addresses = re.findall(
            r'[\w.+%-]+@[\w.-]+\.[A-Za-z]{2,}', line
        )
        for address in addresses:
            name = address.split('@')[0]
            if name not in recipient_list:
                recipient_list.append(name)

save_list('17. Recipient account names:', recipient_list)


# 18. Shortest non-empty line
all_lines = text.splitlines()
non_empty_lines = [line for line in all_lines if line.strip()]

fout.write('\n18. Shortest line:\n')

if non_empty_lines:
    shortest = min(non_empty_lines, key=len)
    fout.write(shortest + '\n')


fout.close()

print('All 18 tasks completed!')
print('Total emails:', len(emails))
print('Results saved to output.txt')