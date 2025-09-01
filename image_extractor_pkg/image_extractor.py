import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2
import os

class ImageExtractor(Node):
    def __init__(self):
        super().__init__('image_extractor')
        self.subscription = self.create_subscription(
            Image,
            '/camera/camera/color/image_raw',  # Change if needed
            self.listener_callback,
            10)
        self.bridge = CvBridge()
        self.image_count = 0
        self.output_dir = '/home/lairlab/sudha/extracted_images'  # Set your output directory here
        os.makedirs(self.output_dir, exist_ok=True)
        self.get_logger().info(f"Saving images to {self.output_dir}")

    def listener_callback(self, msg):
        cv_image = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
        filename = os.path.join(self.output_dir, f"image_{self.image_count:04d}.png")
        cv2.imwrite(filename, cv_image)
        self.get_logger().info(f'Saved {filename}')
        self.image_count += 1

def main(args=None):
    rclpy.init(args=args)
    image_extractor = ImageExtractor()
    rclpy.spin(image_extractor)
    image_extractor.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
