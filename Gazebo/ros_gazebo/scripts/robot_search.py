import rospy
from collections import deque
from geometry_msgs.msg import Twist, Point, Pose
from nav_msgs.msg import Odometry
from sensor_msgs.msg import LaserScan, Imu, Image
from math import atan2, sqrt

class RobotSearch:
    def __init__(self, graph, initial, goal):
        self.graph = graph
        self.initial = initial
        self.goal = goal
        self.path = self.bfs()
        self.current_goal_index = 1
        self.current_pose = Pose()
        self.positions = {
            "Addis Ababa": Point(0, 0, 0),
            "Ambo": Point(-20, 10, 0),
            # Add positions for all states matching the .world file
        }
        self.pub = rospy.Publisher('/cmd_vel', Twist, queue_size=10)
        rospy.Subscriber('/odom', Odometry, self.odom_callback)
        rospy.Subscriber('/scan', LaserScan, self.laser_callback)
        rospy.Subscriber('/imu', Imu, self.imu_callback)
        rospy.Subscriber('/camera/image_raw', Image, self.image_callback)
        self.rate = rospy.Rate(10)

    def bfs(self):
        queue = deque([[self.initial]])
        visited = set()
        while queue:
            path = queue.popleft()
            node = path[-1]
            if node == self.goal:
                return path
            if node not in visited:
                visited.add(node)
                for neighbor in self.graph.get(node, []):
                    queue.append(path + [neighbor])
        return None

    def odom_callback(self, data):
        self.current_pose = data.pose.pose

    def laser_callback(self, data):
        # Placeholder for proximity sensor usage (e.g., obstacle avoidance if added)
        pass

    def imu_callback(self, data):
        # Placeholder for gyroscope
        pass

    def image_callback(self, data):
        # Placeholder for RGB camera
        pass

    def run(self):
        if self.path is None:
            rospy.loginfo("No path found")
            return
        while not rospy.is_shutdown() and self.current_goal_index < len(self.path):
            next_node = self.path[self.current_goal_index]
            goal_pos = self.positions.get(next_node, Point(0, 0, 0))
            dx = goal_pos.x - self.current_pose.position.x
            dy = goal_pos.y - self.current_pose.position.y
            distance = sqrt(dx**2 + dy**2)
            if distance < 0.5:  # Threshold for reaching goal
                self.current_goal_index += 1
                continue
            angle_to_goal = atan2(dy, dx)
            angle_error = angle_to_goal - self.current_pose.orientation.z  # Simplified, use quaternion for real
            twist = Twist()
            twist.linear.x = 0.5 if distance > 0.5 else 0
            twist.angular.z = 0.5 * angle_error
            self.pub.publish(twist)
            self.rate.sleep()
        rospy.loginfo("Reached goal")

if __name__ == '__main__':
    try:
        rospy.init_node('robot_search_node')
        from graphs.figure5_graph import graph  # Create this similarly to figure1_graph.py
        searcher = RobotSearch(graph, "Addis Ababa", "Harar")  # Example initial and goal
        searcher.run()
    except rospy.ROSInterruptException:
        pass