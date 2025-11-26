import cv2
import mediapipe as mp
import time
import directkey 

move_forward = directkey.W
move_backwad = directkey.S
move_right = directkey.D
move_left = directkey.A

# Nuevos botones
button_e = directkey.E
button_space = directkey.SPACE 
button_shifht = directkey.LSHIFT 
button_q = directkey.Q
# Click izquierdo
left_clickDown = directkey.mouseEvent_leftDown
left_clickUp = directkey.mouseEvent_leftUp 
# Click derecho 
right_clickDown = directkey.mouseEvent_rightDown
right_clickUp = directkey.mouseEvent_rightUp 

video = cv2.VideoCapture(0)
video.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
video.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
mp_create=mp.solutions.drawing_utils
mp_driving_hand=mp.solutions.hands

last_wrist_x_left = None
dx_left = 0 
last_wrist_x = None 
last_wrist_y = None
with mp_driving_hand.Hands(max_num_hands = 2, min_detection_confidence=0.3,min_tracking_confidence=0.3) as hands:
    
    while True:
        kloop, image = video.read()
        # Hands take rgb color only and cv make image bgr
        image=cv2.cvtColor(image,cv2.COLOR_BGR2RGB)
        # flags.writeable=False -->> when arr is immutable
        image.flags.writeable=False
        hand_result=hands.process(image)
        image.flags.writeable = True
        # again convert rgb into brg for
        image=cv2.cvtColor(image,cv2.COLOR_RGB2BGR)
        
        # marking hand_landmark using mediapipe
        if hand_result.multi_hand_landmarks:
            for hand_idx, hand_landmark in enumerate(hand_result.multi_hand_landmarks):
                hand_label = hand_result.multi_handedness[hand_idx].classification[0].label

                lm_list = []

                for id, lm in enumerate(hand_landmark.landmark):  
                    h, w, c = image.shape
                    lm_list.append([id, int(lm.x * w), int(lm.y * h)])

                mp_create.draw_landmarks(image, hand_landmark, mp_driving_hand.HAND_CONNECTIONS)
                
                if hand_label == "Left":
                    wrist_x_left = lm_list[0][1]

                    if last_wrist_x_left is not None: 
                        dx_left = wrist_x_left - last_wrist_x_left

                        if dx_left > 15: 
                            directkey.scrollUp()
                    
                        if dx_left < -15: 
                            directkey.scrollDown()

                    last_wrist_x_left = wrist_x_left

                    if lm_list[2][1] < lm_list[4][1]: 
                        directkey.ClickLeftMouse()
                
                    if lm_list[8][2] < lm_list[6][2]: 
                        directkey.ClickRightMouse()

                    if lm_list[12][2] < lm_list[10][2]:
                        directkey.PressKey(directkey.LSHIFT)
                    else: 
                        directkey.ReleaseKey(directkey.LSHIFT)
                    if lm_list[16][2] < lm_list[14][2]: 
                        directkey.PressKey(directkey.E)
                    else: 
                        directkey.ReleaseKey(directkey.E)

                    if lm_list[20][2] < lm_list[18][2]:
                        directkey.PressKey(directkey.Q)
                    else: 
                        directkey.ReleaseKey(directkey.Q)

                # Mano derecha
                if hand_label == "Right":
                    # Botón W
                    if lm_list[8][2] < lm_list[6][2]:
                        directkey.PressKey(directkey.W)
                        #time.sleep((0.08))
                    else: 
                        directkey.ReleaseKey(directkey.W)

                        # Botón S
                    if lm_list[12][2] < lm_list[10][2]:
                        directkey.PressKey(directkey.S)
                        #time.sleep((0.08))
                    else: 
                        directkey.ReleaseKey(directkey.S)
                        
                        # Botón A
                    if lm_list[16][2] < lm_list[14][2]: 
                        directkey.PressKey(directkey.A)
                            #time.sleep((0.08))
                    else: 
                        directkey.ReleaseKey(directkey.A)
                        
                    # Botón D
                    if lm_list[20][2] < lm_list[18][2]:
                        directkey.PressKey(directkey.D)
                    else: 
                        directkey.ReleaseKey(directkey.D)
                        
                        # Botón SPACE
                    if lm_list[2][1] > lm_list[4][1]:
                        directkey.PressKey(directkey.SPACE)
                        time.sleep((1))
                        directkey.ReleaseKey(directkey.SPACE)

                    wrist_x = lm_list[0][1]
                    wrist_y = lm_list[0][2]

                    if last_wrist_x is not None:
                        dx = wrist_x - last_wrist_x 
                        dy = wrist_y - last_wrist_y 

                        directkey.move_mouse(int(dx*3), int(dy*3))
                    last_wrist_x = wrist_x 
                    last_wrist_y = wrist_y
        cv2.imshow("frame", image)
        # ending_game to kill the terminand
        ending_game = cv2.waitKey(1)
        if ending_game == ord('z') or ending_game == ord('Z'):
            break
    video.release()
    cv2.destroyAllWindows