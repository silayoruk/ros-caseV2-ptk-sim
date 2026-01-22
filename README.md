## ptk1350_sim Scripts (ROS)

Bu repo, **sadece benim yazdığım Python scriptlerini** içerir.  
Scriptler, **ptk1350_sim** ROS paketi ile birlikte kullanılmak üzere hazırlanmıştır.

> Not: Bu repo **tek başına bir ROS paketi değildir** (package.xml / CMakeLists.txt içermez).  
> Scriptleri çalıştırmak için, bu repodaki `scripts/` içeriğini mevcut `ptk1350_sim/scripts` klasörüne kopyalamanız gerekir.

## Gereksinimler
- ROS (catkin workspace)
- Workspace içinde `ptk1350_sim` paketinin bulunması

## Topic Bilgileri

### Subscribe
- `/scan` (`sensor_msgs/LaserScan`)

### Publish
- `/cmd_vel` (`geometry_msgs/Twist`)
- `/processed_left_dist` (`std_msgs/Float32`)
- `/processed_right_dist` (`std_msgs/Float32`)

## Kurulum
```bash
git clone https://github.com/silayoruk/ros-caseV2-ptk-sim.git
cd ros-caseV2-ptk-sim
cp -r scripts/* ~/catkin_ws/src/ptk1350_sim/scripts/
chmod +x ~/catkin_ws/src/ptk1350_sim/scripts/*.py
cd ~/catkin_ws
catkin_make
source devel/setup.bash
