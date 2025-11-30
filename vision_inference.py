import cv2
import math
from yolo_pose_model import YOLOPose  # Assume this is your wrapper for YOLOv11
from ontology_handler import update_ontology

class VisionFeatureExtractor:
    def __init__(self, model_path):
        self.model = YOLOPose(model_path)
        self.prev_yc = None

    def process_frame(self, frame, frame_id, delta_time):
        detections = self.model.detect(frame)
        for person in detections:
            x_min, y_min, width, height = person['bbox']
            x_c = x_min + width / 2
            y_c = y_min + height / 2
            r_hw = height / width
            angle = 0.0
            if 'keypoints' in person:
                kp = person['keypoints']
                angle = math.atan2(kp['hip'][1] - kp['shoulder'][1], kp['hip'][0] - kp['shoulder'][0])
            velocity_y = 0.0
            if self.prev_yc is not None:
                velocity_y = (y_c - self.prev_yc) / delta_time
            self.prev_yc = y_c

            update_ontology(
                frame_id=frame_id,
                features={
                    'bboxCenterX': x_c,
                    'bboxCenterY': y_c,
                    'heightWidthRatio': r_hw,
                    'bodyTiltAngle': angle,
                    'verticalVelocity': velocity_y
                }
            )
