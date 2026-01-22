#!/usr/bin/env python3
import rospy
from sensor_msgs.msg import LaserScan
from std_msgs.msg import Float32
from geometry_msgs.msg import Twist

class DistanceNode:
    def __init__(self):
        rospy.init_node("robot_distance_node")
        
        #lidar sensorunden gelen veriyi dinler
        rospy.Subscriber("/scan", LaserScan, self.scan_cb)
        
        self.sol_pub = rospy.Publisher("/processed_left_dist", Float32, queue_size=10)
        self.sag_pub = rospy.Publisher("/processed_right_dist", Float32, queue_size=10)
        
        #robotun tekerleklerine hız gonderir
        self.hiz_pub = rospy.Publisher("/cmd_vel", Twist, queue_size=10)
        
        self._scan_msg = LaserScan()
        self.move_msg = Twist()
        self.sol_mesafe = 0.0
        self.sag_mesafe = 0.0

    def scan_cb(self, msg):
        self._scan_msg = msg

    def execute(self):
        rospy.sleep(1)
        rate = rospy.Rate(10)
        while not rospy.is_shutdown():
            if len(self._scan_msg.ranges) > 0:
                
                #700-850. indisler arasi taranir, robotun solu
                sol_sektor = self._scan_msg.ranges[700:850]
                if len(sol_sektor) > 0:
                    #minimum mesafe alinir
                    #robotun duvara en yakin oldugu mesafe
                    self.sol_mesafe = min(sol_sektor)
                else:
                    self.sol_mesafe = 10.0

                #200-350. indisler arasi taranir, robotun sagi
                sag_sektor = self._scan_msg.ranges[200:350] 
                if len(sag_sektor) > 0:
                    #minimum mesafe alinir
                    #robotun duvara en yakin oldugu mesafe
                    self.sag_mesafe = min(sag_sektor)
                else:
                    self.sag_mesafe = 10.0
                
                #PID kontrolu
                #hata hesabı
                hata = self.sol_mesafe - self.sag_mesafe
                #kazanc degeri
                Kp = 0.12 
                #hata buyudukce donus hizi artar
                donus_hizi = hata * Kp

                #linear.x ileri hiz sabit
                #arttırılıp azaltilabilir
                self.move_msg.linear.x = 0.25 

                #donus hizi
                self.move_msg.angular.z = donus_hizi

                #verileri gonder
                self.hiz_pub.publish(self.move_msg)
                self.sol_pub.publish(self.sol_mesafe)
                self.sag_pub.publish(self.sag_mesafe)
            
            rate.sleep()

if __name__ == "__main__":
    node = DistanceNode()
    node.execute()