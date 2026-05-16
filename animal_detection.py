# Code Block: 
# def resource_path(relative_path):
#     try:
#         base_path = sys._MEIPASS  # PyInstaller temp dir  # type: ignore
#     except AttributeError:
#         base_path = os.path.abspath(".")
# 
#     return os.path.join(base_path, relative_path) 
# Comment: 
# Returns the resource path of the given relative path. Code Block: 
# class AnimalDetector:
# 
#     
#  
#     def __init__(self, warning_callback=None):
#         self.warning_callback = warning_callback
#         self.last_alert_time = 0
#         self.model = YOLO(resource_path("best.pt"))
# 
#         self.running = False
#         self.receiver_email = None  # Will be set from GUI
#         self.cap = None
#         self.wiki_cache = {} 
# 
#         self.classnames = [
#             'antelope', 'bear', 'cheetah', 'human', 'coyote', 'crocodile', 'deer', 'elephant', 'flamingo',
#             'fox', 'giraffe', 'gorilla', 'hedgehog', 'hippopotamus', 'hornbill', 'horse', 'hummingbird', 'hyena',
#             'kangaroo', 'koala', 'leopard', 'lion', 'meerkat', 'mole', 'monkey', 'moose', 'okapi', 'orangutan',
#             'ostrich', 'otter', 'panda', 'pelecaniformes', 'porcupine', 'raccoon', 'reindeer', 'rhino', 'rhinoceros',
#             'snake', 'squirrel', 'swan', 'tiger', 'turkey', 'wolf', 'woodpecker', 'zebra'
#         ]
# 
#         pygame.mixer.init()
#         self.sound_lock = threading.Lock()
#     
#     def set_camera(self, camera_source):
#         if self.cap and self.cap.isOpened():
#             self.cap.release()
#         if isinstance(camera_source, int) or str(camera_source).isdigit():
#             self.cap = cv2.VideoCapture(int(camera_source))
#         else:
#             self.cap = cv2.VideoCapture(str(camera_source))
#         if self.cap.isOpened():
#             print("[DEBUG] Camera opened successfully.")
#         else:
#             print("[ERROR] Failed to open camera.")    
# 
#     def start(self):
#         self.running = True
# 
#     def stop(self):
#         self.running = False
#         if self.cap and self.cap.isOpened():
#             self.cap.release()
# 
#     def get_animal_description(self, animal_name):
#         if animal_name in self.wiki_cache:
#             return self.wiki_cache[animal_name]
# 
#         try:
#             response = requests.get(
#                 f"https://en.wikipedia.org/api/rest_v1/page/summary/{animal_name}"
#             )
#             if response.status_code == 200:
#                 data = response.json()
#                 description = data.get('extract', 'No description available.')
#                 self.wiki_cache[animal_name] = description  # Save to cache
#                 return description
#             else:
#                 return "No description found."
#         except Exception as e:
#             print(f"[Wikipedia Error] {e}")
#             return "Description unavailable due to an error."
# 
#     def set_receiver_email(self, email):
#         print(f"[EMAIL DEBUG] Receiver email set to: {email}")
#         self.receiver_email = email
#         
# 
# 
#     def send_email(self, animal_name):
#         sender_email = "animaldetectorcc@gmail.com"
#         receiver_email = self.receiver_email
#         password = "bqnk nqjs podq hwfu"
# 
#         if not receiver_email:
#             print("Receiver email is not set. Skipping email.")
#             return
# 
#         current_time = datetime.now().strftime('%d-%b-%Y %H:%M:%S')
#         description = self.get_animal_description(animal_name)
# 
#         # ---- Take Snapshot ----
#         snapshot_filename = f"snapshot_{int(time.time())}.jpg"
#         if self.cap:
#             ret, frame = self.cap.read()
#             if ret:
#                 cv2.imwrite(snapshot_filename, frame)
#             else:
#                 print("Failed to capture snapshot.")
#                 snapshot_filename = None
#         else:
#             snapshot_filename = None
# 
#         # ---- Prepare Email ----
#         msg = MIMEMultipart()
#         msg['Subject'] = f"Animal Detected: {animal_name}"
#         msg['From'] = sender_email
#         msg['To'] = receiver_email
# 
#         body = (
#             f"Animal Detected: {animal_name}\n"
#             f"Time: {current_time}\n\n"
#             f"Description:\n{description}"
#         )
#         msg.attach(MIMEText(body, 'plain'))
# 
#         # ---- Attach Snapshot ----
#         if snapshot_filename and os.path.exists(snapshot_filename):
#             with open(snapshot_filename, 'rb') as file:
#                 part = MIMEBase('application', 'octet-stream')
#                 part.set_payload(file.read())
#                 encoders.encode_base64(part)
#                 part.add_header('Content-Disposition', f'attachment; filename="{snapshot_filename}"')
#                 msg.attach(part)
# 
#         # ---- Send Email ----
#         try:
#             with smtplib.SMTP("smtp.gmail.com", 587) as server:
#                 server.starttls()
#                 server.login(sender_email, password)
#                 server.send_message(msg)
#                 print(f"Email sent about {animal_name}")
#         except Exception as e:
#             import traceback
#             print(f"Failed to send email: {e}")
#             traceback.print_exc()
#         finally:
#             if snapshot_filename and os.path.exists(snapshot_filename):
#                 os.remove(snapshot_filename)
# 
# 
# 
#     def play_sound(self):
#         with self.sound_lock:
#             sound = pygame.mixer.Sound('siren-alert-96052.mp3')
#             sound.play()
#             while pygame.mixer.get_busy():
#                 pygame.time.wait(100)
# 
#     def detect_animals(self, frame):
#         result = self.model(frame, stream=True)
# 
#         for info in result:
#             boxes = info.boxes
#             for box in boxes:
#                 confidence = box.conf[0]
#                 confidence = math.ceil(confidence * 100)
#                 class_index = int(box.cls[0])
#                 x1, y1, x2, y2 = box.xyxy[0]
#                 x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)
# 
#                 if confidence > 75 and class_index  800:
#                     
# 
#                     cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 0, 255), 3)
#                     cv2.putText(frame, f'{self.classnames[class_index]} {confidence}%',
#                                 (x1 + 8, y1 + 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
# 
#                     current_time = time.time()
#                     if current_time - self.last_alert_time >= 10:
#                         self.last_alert_time = current_time
#                         print(f"[{time.strftime('%H:%M:%S')}] Detected {self.classnames[class_index]} with {confidence}% confidence")
#                         if self.warning_callback:
#                             self.warning_callback(f"Warning: {self.classnames[class_index]} detected!")
#                         threading.Thread(target=self.play_sound, daemon=True).start()
#                         threading.Thread(target=self.send_email, args=(self.classnames[class_index],), daemon=True).start()
# 
#     def release_camera(self):
#          if self.cap and self.cap.isOpened():
#             self.cap.release() 
# Comment: 
# Initialize the AnimalDetector. Code Block: 
#     def __init__(self, warning_callback=None):
#         self.warning_callback = warning_callback
#         self.last_alert_time = 0
#         self.model = YOLO(resource_path("best.pt"))
# 
#         self.running = False
#         self.receiver_email = None  # Will be set from GUI
#         self.cap = None
#         self.wiki_cache = {} 
# 
#         self.classnames = [
#             'antelope', 'bear', 'cheetah', 'human', 'coyote', 'crocodile', 'deer', 'elephant', 'flamingo',
#             'fox', 'giraffe', 'gorilla', 'hedgehog', 'hippopotamus', 'hornbill', 'horse', 'hummingbird', 'hyena',
#             'kangaroo', 'koala', 'leopard', 'lion', 'meerkat', 'mole', 'monkey', 'moose', 'okapi', 'orangutan',
#             'ostrich', 'otter', 'panda', 'pelecaniformes', 'porcupine', 'raccoon', 'reindeer', 'rhino', 'rhinoceros',
#             'snake', 'squirrel', 'swan', 'tiger', 'turkey', 'wolf', 'woodpecker', 'zebra'
#         ]
# 
#         pygame.mixer.init()
#         self.sound_lock = threading.Lock() 
# Comment: 
# Initialize a new YOLO model. Code Block: 
#     def set_camera(self, camera_source):
#         if self.cap and self.cap.isOpened():
#             self.cap.release()
#         if isinstance(camera_source, int) or str(camera_source).isdigit():
#             self.cap = cv2.VideoCapture(int(camera_source))
#         else:
#             self.cap = cv2.VideoCapture(str(camera_source))
#         if self.cap.isOpened():
#             print("[DEBUG] Camera opened successfully.")
#         else:
#             print("[ERROR] Failed to open camera.")     
# Comment: 
# Set the camera to the specified source. Code Block: 
#     def start(self):
#         self.running = True 
# Comment: 
# Start the application. Code Block: 
#     def stop(self):
#         self.running = False
#         if self.cap and self.cap.isOpened():
#             self.cap.release() 
# Comment: 
# Stop the application. Code Block: 
#     def get_animal_description(self, animal_name):
#         if animal_name in self.wiki_cache:
#             return self.wiki_cache[animal_name]
# 
#         try:
#             response = requests.get(
#                 f"https://en.wikipedia.org/api/rest_v1/page/summary/{animal_name}"
#             )
#             if response.status_code == 200:
#                 data = response.json()
#                 description = data.get('extract', 'No description available.')
#                 self.wiki_cache[animal_name] = description  # Save to cache
#                 return description
#             else:
#                 return "No description found."
#         except Exception as e:
#             print(f"[Wikipedia Error] {e}")
#             return "Description unavailable due to an error." 
# Comment: 
# Get animal description for the given animal name. Code Block: 
#     def set_receiver_email(self, email):
#         print(f"[EMAIL DEBUG] Receiver email set to: {email}")
#         self.receiver_email = email 
# Comment: 
# Set the receiver email. Code Block: 
#     def send_email(self, animal_name):
#         sender_email = "animaldetectorcc@gmail.com"
#         receiver_email = self.receiver_email
#         password = "bqnk nqjs podq hwfu"
# 
#         if not receiver_email:
#             print("Receiver email is not set. Skipping email.")
#             return
# 
#         current_time = datetime.now().strftime('%d-%b-%Y %H:%M:%S')
#         description = self.get_animal_description(animal_name)
# 
#         # ---- Take Snapshot ----
#         snapshot_filename = f"snapshot_{int(time.time())}.jpg"
#         if self.cap:
#             ret, frame = self.cap.read()
#             if ret:
#                 cv2.imwrite(snapshot_filename, frame)
#             else:
#                 print("Failed to capture snapshot.")
#                 snapshot_filename = None
#         else:
#             snapshot_filename = None
# 
#         # ---- Prepare Email ----
#         msg = MIMEMultipart()
#         msg['Subject'] = f"Animal Detected: {animal_name}"
#         msg['From'] = sender_email
#         msg['To'] = receiver_email
# 
#         body = (
#             f"Animal Detected: {animal_name}\n"
#             f"Time: {current_time}\n\n"
#             f"Description:\n{description}"
#         )
#         msg.attach(MIMEText(body, 'plain'))
# 
#         # ---- Attach Snapshot ----
#         if snapshot_filename and os.path.exists(snapshot_filename):
#             with open(snapshot_filename, 'rb') as file:
#                 part = MIMEBase('application', 'octet-stream')
#                 part.set_payload(file.read())
#                 encoders.encode_base64(part)
#                 part.add_header('Content-Disposition', f'attachment; filename="{snapshot_filename}"')
#                 msg.attach(part)
# 
#         # ---- Send Email ----
#         try:
#             with smtplib.SMTP("smtp.gmail.com", 587) as server:
#                 server.starttls()
#                 server.login(sender_email, password)
#                 server.send_message(msg)
#                 print(f"Email sent about {animal_name}")
#         except Exception as e:
#             import traceback
#             print(f"Failed to send email: {e}")
#             traceback.print_exc()
#         finally:
#             if snapshot_filename and os.path.exists(snapshot_filename):
#                 os.remove(snapshot_filename) 
# Comment: 
# Send animal Detected email to the receiver. Code Block: 
#     def play_sound(self):
#         with self.sound_lock:
#             sound = pygame.mixer.Sound('siren-alert-96052.mp3')
#             sound.play()
#             while pygame.mixer.get_busy():
#                 pygame.time.wait(100) 
# Comment: 
# Play a sound. Code Block: 
#     def detect_animals(self, frame):
#         result = self.model(frame, stream=True)
# 
#         for info in result:
#             boxes = info.boxes
#             for box in boxes:
#                 confidence = box.conf[0]
#                 confidence = math.ceil(confidence * 100)
#                 class_index = int(box.cls[0])
#                 x1, y1, x2, y2 = box.xyxy[0]
#                 x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)
# 
#                 if confidence > 75 and class_index  800:
#                     
# 
#                     cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 0, 255), 3)
#                     cv2.putText(frame, f'{self.classnames[class_index]} {confidence}%',
#                                 (x1 + 8, y1 + 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
# 
#                     current_time = time.time()
#                     if current_time - self.last_alert_time >= 10:
#                         self.last_alert_time = current_time
#                         print(f"[{time.strftime('%H:%M:%S')}] Detected {self.classnames[class_index]} with {confidence}% confidence")
#                         if self.warning_callback:
#                             self.warning_callback(f"Warning: {self.classnames[class_index]} detected!")
#                         threading.Thread(target=self.play_sound, daemon=True).start()
#                         threading.Thread(target=self.send_email, args=(self.classnames[class_index],), daemon=True).start() 
# Comment: 
# Detect animals for a given frame. Code Block: 
#     def release_camera(self):
#          if self.cap and self.cap.isOpened():
#             self.cap.release() 
# Comment: 
# Release the camera. 
import math
import smtplib
import threading
import pygame
import time
from email.mime.text import MIMEText
import cv2
from ultralytics import YOLO
import requests
from datetime import datetime
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
import os
import sys, os

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS  # PyInstaller temp dir  # type: ignore
    except AttributeError:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)


class AnimalDetector:

    
 
    def __init__(self, warning_callback=None):
        self.warning_callback = warning_callback
        self.last_alert_time = 0
        self.model = YOLO(resource_path("best.pt"))

        self.running = False
        self.receiver_email = None  # Will be set from GUI
        self.cap = None
        self.wiki_cache = {} 

        self.classnames = [
            'antelope', 'bear', 'cheetah', 'human', 'coyote', 'crocodile', 'deer', 'elephant', 'flamingo',
            'fox', 'giraffe', 'gorilla', 'hedgehog', 'hippopotamus', 'hornbill', 'horse', 'hummingbird', 'hyena',
            'kangaroo', 'koala', 'leopard', 'lion', 'meerkat', 'mole', 'monkey', 'moose', 'okapi', 'orangutan',
            'ostrich', 'otter', 'panda', 'pelecaniformes', 'porcupine', 'raccoon', 'reindeer', 'rhino', 'rhinoceros',
            'snake', 'squirrel', 'swan', 'tiger', 'turkey', 'wolf', 'woodpecker', 'zebra'
        ]

        pygame.mixer.init()
        self.sound_lock = threading.Lock()
    
    def set_camera(self, camera_source):
        if self.cap and self.cap.isOpened():
            self.cap.release()
        if isinstance(camera_source, int) or str(camera_source).isdigit():
            self.cap = cv2.VideoCapture(int(camera_source))
        else:
            self.cap = cv2.VideoCapture(str(camera_source))
        if self.cap.isOpened():
            print("[DEBUG] Camera opened successfully.")
        else:
            print("[ERROR] Failed to open camera.")    

    def start(self):
        self.running = True

    def stop(self):
        self.running = False
        if self.cap and self.cap.isOpened():
            self.cap.release()

    def get_animal_description(self, animal_name):
        if animal_name in self.wiki_cache:
            return self.wiki_cache[animal_name]

        try:
            response = requests.get(
                f"https://en.wikipedia.org/api/rest_v1/page/summary/{animal_name}"
            )
            if response.status_code == 200:
                data = response.json()
                description = data.get('extract', 'No description available.')
                self.wiki_cache[animal_name] = description  # Save to cache
                return description
            else:
                return "No description found."
        except Exception as e:
            print(f"[Wikipedia Error] {e}")
            return "Description unavailable due to an error."

    def set_receiver_email(self, email):
        print(f"[EMAIL DEBUG] Receiver email set to: {email}")
        self.receiver_email = email
        


    def send_email(self, animal_name):
        sender_email = "animaldetectorcc@gmail.com"
        receiver_email = self.receiver_email
        password = "bqnk nqjs podq hwfu"

        if not receiver_email:
            print("Receiver email is not set. Skipping email.")
            return

        current_time = datetime.now().strftime('%d-%b-%Y %H:%M:%S')
        description = self.get_animal_description(animal_name)

        # ---- Take Snapshot ----
        snapshot_filename = f"snapshot_{int(time.time())}.jpg"
        if self.cap:
            ret, frame = self.cap.read()
            if ret:
                cv2.imwrite(snapshot_filename, frame)
            else:
                print("Failed to capture snapshot.")
                snapshot_filename = None
        else:
            snapshot_filename = None

        # ---- Prepare Email ----
        msg = MIMEMultipart()
        msg['Subject'] = f"Animal Detected: {animal_name}"
        msg['From'] = sender_email
        msg['To'] = receiver_email

        body = (
            f"Animal Detected: {animal_name}\n"
            f"Time: {current_time}\n\n"
            f"Description:\n{description}"
        )
        msg.attach(MIMEText(body, 'plain'))

        # ---- Attach Snapshot ----
        if snapshot_filename and os.path.exists(snapshot_filename):
            with open(snapshot_filename, 'rb') as file:
                part = MIMEBase('application', 'octet-stream')
                part.set_payload(file.read())
                encoders.encode_base64(part)
                part.add_header('Content-Disposition', f'attachment; filename="{snapshot_filename}"')
                msg.attach(part)

        # ---- Send Email ----
        try:
            with smtplib.SMTP("smtp.gmail.com", 587) as server:
                server.starttls()
                server.login(sender_email, password)
                server.send_message(msg)
                print(f"Email sent about {animal_name}")
        except Exception as e:
            import traceback
            print(f"Failed to send email: {e}")
            traceback.print_exc()
        finally:
            if snapshot_filename and os.path.exists(snapshot_filename):
                os.remove(snapshot_filename)



    def play_sound(self):
        with self.sound_lock:
            sound = pygame.mixer.Sound('siren-alert-96052.mp3')
            sound.play()
            while pygame.mixer.get_busy():
                pygame.time.wait(100)

    def detect_animals(self, frame):
        result = self.model(frame, stream=True)

        for info in result:
            boxes = info.boxes
            for box in boxes:
                confidence = box.conf[0]
                confidence = math.ceil(confidence * 100)
                class_index = int(box.cls[0])
                x1, y1, x2, y2 = box.xyxy[0]
                x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)

                if confidence > 75 and class_index < len(self.classnames) and (x2 - x1) * (y2 - y1) > 800:
                    

                    cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 0, 255), 3)
                    cv2.putText(frame, f'{self.classnames[class_index]} {confidence}%',
                                (x1 + 8, y1 + 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)

                    current_time = time.time()
                    if current_time - self.last_alert_time >= 10:
                        self.last_alert_time = current_time
                        print(f"[{time.strftime('%H:%M:%S')}] Detected {self.classnames[class_index]} with {confidence}% confidence")
                        if self.warning_callback:
                            self.warning_callback(f"Warning: {self.classnames[class_index]} detected!")
                        threading.Thread(target=self.play_sound, daemon=True).start()
                        threading.Thread(target=self.send_email, args=(self.classnames[class_index],), daemon=True).start()

    def release_camera(self):
         if self.cap and self.cap.isOpened():
            self.cap.release()
