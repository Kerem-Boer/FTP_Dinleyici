from datetime import datetime
import ftplib
import time

ftp = ftplib.FTP("192.168.0.12")
ftp.login("stajyer","Boer2637#")
ftp.set_pasv(True)
print("Connected to FTP server")
print(ftp.getwelcome())

Local_Path = "C:/Users/kerem.ozcakir/Desktop/Test/"
previous_files = set(ftp.nlst())


def download_file(filename):
    ftp.cwd('/')
    with open(Local_Path + filename, 'wb') as local_file:
       ftp.retrbinary(f'RETR {filename}', local_file.write)

#def upload_file(filename):
#    ftp.cwd('/Islenmis')
#    with open(Local_Path + filename, 'rb')as local_file:
#        ftp.storbinary(f'STOR {filename}', local_file)

def move_file(filename):
    name_parts = filename.split(".")
    new_filename = f"{name_parts[0]}_islendi_{date_str}.{name_parts[1]}"
    ftp.rename(filename, f'/Islenmis/{new_filename}')

while True:
    ftp.cwd('/')

    current_files = set(ftp.nlst())
    new_files = current_files - previous_files

    if new_files:
        for filename in new_files:
            print(f"New file detected: {filename}")
            #print("Main klasor")
            #ftp.dir()
        for filename in new_files:
            download_file(filename)
            print(f"Downloaded: {filename}")
            date_str = datetime.now().strftime("%Y-%m-%d_%H-%M")
            print("islendi, tasindi")
            move_file(filename)

           #print(f"Uploading: {filename}")
           #upload_file(filename)
            #print("Islenmis klasor")
            #ftp.dir()

    previous_files = current_files
    time.sleep(0.5)
