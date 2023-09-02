#
#
########################################################################
#
#
###### Ameya Cloud Solutions - Booster Pack Project ######
###### CEO Ganesan Vertiselvan      ######
###### Proj. Mgr. Pankaj Kaushika   ######
###### DS-Int. Mangesh Bhattachayra ######
#
#
########################################################################
# Preprocessing Python programme to read and analyze the Linux_2k.log file

import re
import csv

# Function to extract components from log entry


def extract_components(line):
    auth_failure_match = re.search(r'authentication failure', line, re.IGNORECASE)
    date_match = re.search(r'^\w{3} \d{1,2}', line)
    time_match = re.search(r'\d{2}:\d{2}:\d{2}', line)
    year_match = re.search(r'\d{4}', line)
    packages_match = re.findall(r'(sshd|su|ftpd|snmpd|klogind|gdm|xinetd|syslogd)', line)  # Using findall to get all package matches

    auth_failure = 'Authentication failure' if auth_failure_match else ''
    date = date_match.group() if date_match else ''
    time = time_match.group() if time_match else ''
    year = year_match.group() if year_match else ''
    # Join package matches with comma and space
    packages = ', '.join(packages_match)

    return auth_failure, date, time, year, packages


# Read the .log file and process lines
# Replace with the actual path to your .log file
log_file_path = 'Ameya-loghub-master/Ameya-loghub-master/Linux/Linux_2k_Copy.log'
# Replace with the desired path for the CSV output
csv_file_path = 'Ameya-loghub-master/Ameya-loghub-master/Linux/Linux_2k_Copy.csv'

with open(log_file_path, 'r') as log_file:
    log_lines = log_file.readlines()

preprocessed_data = []

for line in log_lines:
    auth_failure, date, time, year, packages = extract_components(line)
    preprocessed_data.append((auth_failure, date, time, year, packages))

# Write preprocessed data to a CSV file
with open(csv_file_path, 'w', newline='') as csv_file:
    csv_writer = csv.writer(csv_file)

    # Write header
    csv_writer.writerow(['Authentication Failure', 'Month-Date', 'HH:mm:ss', 'Year', 'Packages'])

    for row in preprocessed_data:
        csv_writer.writerow(row)

print(f'Log file {log_file_path} has been preprocessed and saved as {csv_file_path}')
