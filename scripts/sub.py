#!/usr/bin/env python3
import rospy
from sensor_msgs.msg import LaserScan
from std_msgs.msg import Float32
from geometry_msgs.msg import Twist # Robotu hareket ettirmek için gerekli

class DistanceNode:
    def __init__(self):
        rospy.init_node("robot_distance_node")
        
        rospy.Subscriber("/scan", LaserScan, self.scan_cb)
        
        self.range_pub = rospy.Publisher("/processed_left_dist", Float32, queue_size=10)
        
        self.hiz_pub = rospy.Publisher("/cmd_vel", Twist, queue_size=10)
        
        self._scan_msg = LaserScan()

        self.move_msg = Twist()
        self.sol_mesafe = 0.0

    def scan_cb(self, msg):
        self._scan_msg = msg
    def execute(self):
            rospy.sleep(1)
            rate = rospy.Rate(10)
            while not rospy.is_shutdown():
                # Güvenlik kontrolü: Veri geldi mi?
                if len(self._scan_msg.ranges) > 0:
                    
                    # ÇÖZÜM BURADA:
                    # 770. indis civarındaki geniş bir alanı (sektörü) alıyoruz.
                    # Örneğin 700 ile 840 arası (Robotun tam solu)
                    # Not: Lidar'ın toplam veri sayısına göre bu aralık değişebilir ama 
                    # genelde sol tarafı kapsayan bir dilim iş görür.
                    
                    # Listeyi dilimliyoruz (Slicing)
                    sol_sektor = self._scan_msg.ranges[700:850]
                    
                    # Bu sektördeki "sonsuz" (inf) değerleri temizlemek gerekebilir 
                    # ama basitçe min() fonksiyonu ile en yakın engeli buluyoruz.
                    if len(sol_sektor) > 0:
                        self.sol_mesafe = min(sol_sektor)
                    else:
                        self.sol_mesafe = 10.0 # Veri yoksa uzak varsay

                    self.move_msg.linear.x = 0.2
                    
                    # Mantık aynı kalıyor ama artık sol_mesafe hatasız
                    if self.sol_mesafe > 3.2:
                        self.move_msg.angular.z = 0.35
                        print(f"Mesafe {self.sol_mesafe:.2f}m: Sola Yoneliyor (Uzak)")
                    
                    elif self.sol_mesafe < 2.8:
                        self.move_msg.angular.z = -0.35
                        print(f"Mesafse {self.sol_mesafe:.2f}m: Saga Yoneliyor (Yakin)")
                    
                    else:
                        self.move_msg.angular.z = 0.0
                        print(f"Mesafe {self.sol_mesafe:.2f}m: Ideal Rota")

                    self.hiz_pub.publish(self.move_msg)
                    self.range_pub.publish(self.sol_mesafe)
                
                rate.sleep()

if __name__ == "__main__":
    node = DistanceNode()
    node.execute()