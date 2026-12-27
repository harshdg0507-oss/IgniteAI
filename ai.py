import cv2
import numpy as np
import pygame
import pyautogui

screen_width, screen_height = pyautogui.size()
cap_webcam = cv2.VideoCapture(0)
video_path = 'modi.jpeg'
cap_video = None
external_audio_path = 'nmd.wav'

pygame.mixer.init()
pygame.mixer.music.load(external_audio_path)

lower_color = np.array([80, 40, 150])
upper_color = np.array([100, 255, 255])

video_started = False
paused = False

cv2.namedWindow('Augmented Reality Video', cv2.WINDOW_NORMAL)
cv2.setWindowProperty('Augmented Reality Video', cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)

while cap_webcam.isOpened():
    ret_webcam, frame_webcam = cap_webcam.read()
    if not ret_webcam:
        break

    frame_webcam = cv2.flip(frame_webcam, 1)
    frame_webcam = cv2.resize(frame_webcam, (screen_width, screen_height))
    overlay = np.zeros((screen_height, screen_width, 3), dtype=np.uint8)

    if video_started and not paused:
        ret_video, frame_video = cap_video.read()
        if not ret_video:
            cap_video.set(cv2.CAP_PROP_POS_FRAMES, 0)
            pygame.mixer.music.play()
            continue

        frame_video = cv2.resize(frame_video, (screen_width, screen_height))
        hsv = cv2.cvtColor(frame_video, cv2.COLOR_BGR2HSV)
        mask = cv2.inRange(hsv, lower_color, upper_color)
        mask_inv = cv2.bitwise_not(mask)
        fg_video = cv2.bitwise_and(frame_video, frame_video, mask=mask_inv)
        bg_webcam = cv2.bitwise_and(frame_webcam, frame_webcam, mask=mask)
        overlay = cv2.add(bg_webcam, fg_video)
    else:
        overlay = frame_webcam

    cv2.imshow('Augmented Reality Video', overlay)
    key = cv2.waitKey(1) & 0xFF

    if key == ord('s') and not video_started:
        cap_video = cv2.VideoCapture(video_path)
        pygame.mixer.music.play()
        video_started = True
    elif key == ord('p') and video_started:  # Pause/Resume
        paused = not paused
        if paused:
            pygame.mixer.music.pause()
        else:
            pygame.mixer.music.unpause()
    elif key == ord('r') and video_started:  # Restart
        cap_video.set(cv2.CAP_PROP_POS_FRAMES, 0)
        pygame.mixer.music.stop()
        pygame.mixer.music.play()
        paused = False
    elif key == 27:  # ESC to exit
        break

cap_webcam.release()
if cap_video:
    cap_video.release()
cv2.destroyAllWindows()
pygame.mixer.quit()