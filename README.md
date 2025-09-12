# Image Extractor Package

A ROS2 package for extracting and saving images from the RealSense camera feed in the Kinova Bistable Structures project.

## Overview

This package subscribes to the RealSense camera's color image topic and saves the incoming images to a specified directory. It's useful for:
- Collecting training data
- Debugging vision-based operations
- Recording experimental results

## Features

- Subscribes to RealSense camera color image topic
- Automatically creates output directory if it doesn't exist
- Saves images in PNG format with sequential numbering
- Uses OpenCV for image processing
- Provides real-time logging of saved images

## Prerequisites

- ROS2 Jazzy
- OpenCV
- cv_bridge
- Python 3
- RealSense camera node running

## Installation

The package is part of the main project workspace. To build it:

```bash
# From the workspace root
colcon build --packages-select image_extractor_pkg
source install/setup.bash
```

## Usage

1. Make sure the RealSense camera is running:
```bash
# Standard launch
ros2 run realsense2_camera realsense2_camera_node

# Or launch with custom parameters (e.g., set RGB camera resolution and framerate)
ros2 launch realsense2_camera rs_launch.py rgb_camera.profile:=1280x720x30

# Other useful parameters:
# - depth_module.profile:="640x480x30" (or other resolutions)
# See the realsense2_camera documentation for a full list.
```

2. Run the image extractor node:
```bash
ros2 run image_extractor_pkg image_extractor
```

### Configuration

By default, the node:
- Subscribes to `/camera/camera/color/image_raw`
- Saves images to `/home/lairlab/sudha/extracted_images`
- Names files as `image_XXXX.png` where XXXX is a sequential number

To modify these settings, edit the parameters in `image_extractor.py`.

## Topics

### Subscribed Topics
- `/camera/camera/color/image_raw` ([sensor_msgs/Image](http://docs.ros.org/en/noetic/api/sensor_msgs/html/msg/Image.html))
  - The raw color image from the RealSense camera

## File Format

Images are saved as PNG files with the following naming convention:
```
image_0000.png
image_0001.png
image_0002.png
...
```

## Troubleshooting

1. **No images being saved**
   - Check if the RealSense camera node is running
   - Verify the topic name matches your camera configuration
   - Ensure the output directory is writable

2. **Permission Issues**
   - Check if the output directory exists and has proper permissions
   - Run `chmod` if needed to set correct permissions

## License

TODO: Add license information

## Contributors

[List Contributors]
