# Fall Detection with Ontology Fusion

This project detects human falls using video (YOLOv11 pose) and accelerometer data, enhanced by ontology reasoning.

## Components
- `vision_inference.py`: Extracts pose features from video.
- `sensor_processing.py`: Processes accelerometer CSV data.
- `reasoning_engine.py`: Performs reasoning using ontology.

## How to Run
1. Install dependencies:  
   `pip install -r requirements.txt`
2. Run modules:
   - Vision: `python vision_inference.py`
   - Sensor: `python sensor_processing.py`
   - Ontology: `python reasoning_engine.py`
