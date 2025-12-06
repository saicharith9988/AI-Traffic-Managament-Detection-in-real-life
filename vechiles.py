import cv2


car_cascade = cv2.CascadeClassifier(r"C:\Users\saich\OneDrive\Desktop\Vehicle-Detection-and-Counting-main\haarcascade_car.xml")
if car_cascade.empty():
    raise IOError("Error: Cascade file not loaded. Check the path and file.")


cap = cv2.VideoCapture(r"C:\Users\saich\OneDrive\Desktop\Vehicle-Detection-and-Counting-main\Video1.mp4")


line_height = 550
offset = 10
vehicles = 0
centroids = []

def get_centroid(x, y, w, h):
    cx = x + int(w / 2)
    cy = y + int(h / 2)
    return cx, cy

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    cars = car_cascade.detectMultiScale(gray, 1.1, 2)

    
    cv2.line(frame, (0, line_height), (frame.shape[1], line_height), (0, 255, 0), 2)

    
    for (x, y, w, h) in cars:
        cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
        cx, cy = get_centroid(x, y, w, h)
        cv2.circle(frame, (cx, cy), 5, (0, 255, 0), -1)

        
        if (line_height - offset) < cy < (line_height + offset):
            if (cx, cy) not in centroids:
                centroids.append((cx, cy))
                vehicles += 1

    
    if vehicles > 15:
        signal = "GREEN"
        color = (0, 255, 0)
    elif vehicles > 5:
        signal = "YELLOW"
        color = (0, 255, 255)
    else:
        signal = "RED"
        color = (0, 0, 255)

    
    cv2.putText(frame, f"Vehicles Counted: {vehicles}", (20, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
    cv2.putText(frame, f"Signal: {signal}", (20, 90),
                cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)

    cv2.imshow("Smart Vehicle Counter + Signal", frame)

    if cv2.waitKey(1) == 27:  
        break

cap.release()
cv2.destroyAllWindows()