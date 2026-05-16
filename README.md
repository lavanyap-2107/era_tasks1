Disclaimer: used llms and ai in writing the node codes however understand the logic now, did ros2 part by myself.

Task overview:
- constains 3 nodes-- 1) mock publisher publishes random joint states i.e. 3 thetas and also publishes recording or not. Provides service of setting            recording to true or false
2)forward kinematics node subscribes to joint states and calculates and publishes the end effector position using the mathematical equations given in fk node code
3) data collector node is subscribed to the joint states, end effector position and recording(true/false) and records when recording is on and saves the data in json files.

to run this:
 cd ~/ros2_ws
 colcon build
 source install/setup.bash
 ros2 launch data_pipeline pipeline.launch.py

 in another terminal,
 cd ~/ros2_ws
 source install/setup.bash
 ros2 service call /set_recording std_srvs/srv/SetBool "{data: true}" 
 then after few secs, ros2 service call /set_recording std_srvs/srv/SetBool "{data: false}"
 wait for few seconds to show saved json files.


logic for mock publisher node:
imports
then creates a joint state publisher, parameters are-- Jointstate is type of message being sent. /joint_states is topic name, 10 is the queue size which stores last 10 messages if subscriber is slow, then same with recording status publisher, 
then creates service /set_recording. Timer calls publish joint states every 0.5 seconds.
the function recording_callback is run wheneer service is called, data is requested from the user whether true or false, create messages like data:true, publishes if recording= true/false and finally creates service responses.
publish_joint_state publishes random thetas in an array and further topic /joint_states get these angles and publishes recording states continuously.


logic for fk node:
this contains just basic mathematical equations after getting the joint state angles from the mock publisher node. It computes the end effector position and publishes them.

logic for data collector node:
it is subscribed to mock publisher node and fk nodes and records these data whenever recording is on and saves these data in json files. 