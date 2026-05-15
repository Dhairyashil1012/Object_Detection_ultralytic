# import cv2

# from ultralytics import YOLO

# # Load the YOLO26 model
# model = YOLO("yolo26n.pt")

# # Open the video file
# video_path = r"istockphoto-2101655979-640_adpp_is.mp4"
# cap = cv2.VideoCapture(video_path)

# # Loop through the video frames
# while cap.isOpened():
#     # Read a frame from the video
#     success, frame = cap.read()

#     if success:
#         # Run YOLO26 tracking on the frame, persisting tracks between frames
#         results = model.track(frame, persist=True)

#         # Visualize the results on the frame
#         annotated_frame = results[0].plot()

#         # Display the annotated frame
#         cv2.imshow("YOLO26 Tracking", annotated_frame)

#         # Break the loop if 'q' is pressed
#         if cv2.waitKey(1) & 0xFF == ord("q"):
#             break
#     else:
#         # Break the loop if the end of the video is reached
#         break

# # Release the video capture object and close the display window
# cap.release()
# cv2.destroyAllWindows()


import cv2
from ultralytics import YOLO

# Load the YOLO model
model = YOLO("yolo26n.pt")

# Open the video file
video_path = "istockphoto-2101655979-640_adpp_is.mp4"
cap = cv2.VideoCapture(video_path)

# Get video properties
# frame_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
# frame_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
frame_width = 1280
frame_height = 720
fps = int(cap.get(cv2.CAP_PROP_FPS))

# Create VideoWriter object
out = cv2.VideoWriter(
    "output.mp4",
    cv2.VideoWriter_fourcc(*"mp4v"),
    fps,
    (frame_width, frame_height)
)

# Loop through the video frames
while cap.isOpened():

    # Read a frame from the video
    success, frame = cap.read()

    if success:

        # Run YOLO tracking
        results = model.track(frame, persist=True)

        # Visualize results
        annotated_frame = results[0].plot()

        # Save frame to output video
        out.write(annotated_frame)

        # Display the frame
        cv2.imshow("YOLO Tracking", annotated_frame)

        # Exit on pressing q
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    else:
        break

# Release resources
cap.release()
out.release()
cv2.destroyAllWindows()
