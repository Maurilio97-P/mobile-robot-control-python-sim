---
type: module
---
![](https://i.imgur.com/FQwMIEl.png)

#Physics #Engineering #Robotics #Mobile_Robots #Control_Theory 

*Related*:
* [[ℹ️ Autonomous Mobile Robots by ETHzürich (MOC)]]
	* [[Chapter 3 - Wheeled Kinematics (by Paul Furgale)]]

[[Module 1 - Introduction to Controls and Dynamical Models|🔙 Previous Part]] | [[Module 3 - Introduction to Linear State-Space Control Theory|Next Part 🔜]]

[[ℹ️ Control Of Mobile Robots by GeorgiaTech (MOC)| ↩️ Go Back]]

**Table of Contents:**
```toc 
```

- - - 
## A) Introduction to Module 2: Control of Mobile Robots (🎦 video 2.1)

> [!todo]- Driving Robots Around 
> Video: [https://youtu.be/Cdm0WR5Mrwc](https://youtu.be/Cdm0WR5Mrwc)
><iframe width="560" height="315" src="https://www.youtube.com/embed/Cdm0WR5Mrwc?si=dw8IWP-jKw1tyDUL" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

Welcome to Module 2 of the course on **Control of Mobile Robots**. 

In *Module 1*, we discussed control theory as a general tool for managing systems. 

![](https://i.imgur.com/lY16bjJ.png)

In *this module*, we will focus specifically on **mobile robots** as the target application.

![](https://i.imgur.com/8fA5xwN.png)

- - - 
### A.1) How Do We Drive a Robot From Point A to Point B?

**Key Question**: *How Do We Drive a Robot From Point A to Point B?*

Consider moving a robot from a **point A** to a **point B**. 

![|400](https://i.imgur.com/TOBL3XS.png)

Before answering how to achieve this, we must first identify what is needed:

1. **Measuring the Goal’s Position and Turning it into Control Action**:
   - The robot must know where the target is.
   - This information must then be transformed into a control action.
	![](https://i.imgur.com/PrmxqrF.png)
	**Note**: *Designing the Controller:
   - We already have some foundational knowledge of controller design.
   - The controller will translate goal information into actionable commands.

2. **Understanding the Robot’s Sensors**:
   - To know about the environment and itself, the robot relies on **sensors**.
   - We’ll explore **sensor models**, which:
     - Abstractly represent how sensors gather information.
     - Ensure the data is trustworthy for our controllers.
    ![](https://i.imgur.com/DBStblp.png)

3. **Modeling the Robot**:
   - To predict how the robot will behave under certain commands, we need **robot models**.
	   ![](https://i.imgur.com/Nxy5abG.png)


- - -
### A.2) Goals of this Module (Differential Drive Robot)

For this module, we’ll focus on **[[differential drive robot models]]** and their [[dynamics]].

![](https://i.imgur.com/osMW0oz.png)

> [!warning]- **What’s NOT Covered in this Module**:
> We won’t dive into advanced [[perception]].
>
![](https://i.imgur.com/uyv9BSJ.png)
>
>Instead, we’ll use **abstract sensor models** that provide sufficient information for the task at hand.
>
![](https://i.imgur.com/nCy3EDK.png)

- - -
### A.3) Key Realizations About Robot Control (The World is Dynamic)

When designing controllers for robots navigating real-world environments, there are two crucial truths:

1. **The World is Fundamentally Unknown**:
   - You can’t know the exact position of every obstacle (e.g., chairs in a building or trees in a forest).
	![](https://i.imgur.com/ETzENkT.png)

2. **The World is Dynamic**:
   - People move chairs, and wind makes trees sway. Therefore, static, pre-planned controllers often fail.
	![](https://i.imgur.com/SYzDSI9.png)

#### A.3.1) Introduction to Behavior-Based Control (Divide and Conquer)

To address these challenges, roboticists divide tasks into smaller **[[behaviors]]**.

Each behavior represents a primitive control action tailored to specific situations.

 **Examples of Behaviors:**
- **Go-to-Goal**: Drive to a specific waypoint or target.
- **Avoid Obstacles**: Avoid colliding with obstacles while moving.
- **Follow Wall**: Navigate by maintaining proximity to a wall (useful in structured environments).
- **Track Moving Goals**: Adapt to goals that move dynamically.

These behaviors can be combined to handle complex scenarios.
![](https://i.imgur.com/qC8N1cV.png)

- -- - 
### A.4) Behavior Demonstration Through Examples

#### A.4.1) Example1: Behavior vs. Planner-Based Approach

**Planner-Based**: When new information arises, the robot recalculates an entire plan, causing delays.
	![](https://i.imgur.com/cfKSr3T.png)
	![](https://i.imgur.com/8VRSnsK.png)

**Behavior-Based**: When new information (e.g., an obstacle) appears:
 - The robot temporarily switches to an **avoid-obstacle behavior**.
 - Once clear, it resumes its **follow-plan behavior**.
- Result: Behavior-based control is faster and more adaptive.
	![](https://i.imgur.com/zaKVLzj.png)
	![](https://i.imgur.com/BAG6wxJ.png)

#### A.4.2) Example2: Dynamic Arc Behaviors

 A **Segway robot** navigates using **arc behaviors**.
   - Each behavior corresponds to a specific arc trajectory (varying sizes and shapes).
   - The robot switches between these arc behaviors dynamically.

![](https://i.imgur.com/D12AZ5Q.png)

- - -
### A.5) Motivation: Learning Goals for Module 2

By the end of this module, you will:
- Understand how to design **individual behaviors** (e.g., go-to-goal, avoid-obstacle).
- Learn how to **combine behaviors** effectively to create adaptive and robust robot controllers.

- - - 
## B) Differential Drive Robot Model and Unicycle Model (🎦 video 2.2)

> [!todo]- Differential Drive Robots 
> Video: [https://youtu.be/aE7RQNhwnPQ](https://youtu.be/aE7RQNhwnPQ)
><iframe width="560" height="315" src="https://www.youtube.com/embed/aE7RQNhwnPQ?si=KZuc-UEEnwK8CdJn" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

### B.1) The Differential Drive Robot Model

When designing controllers for robots, we need models to predict and influence how robots behave. 

The first model we'll discuss is the **Differential Drive Mobile Robot Model**, one of the most common in robotics.

![](https://i.imgur.com/osMW0oz.png)

![](https://i.imgur.com/cA8GYQD.png)

#### B.1.1) Wheels of a Differential Drive Robot

> [!FAQ] Note
> The following **graphic** represents the **parts** of a ***mobile robot*** that are *important* for the **kinematic model**. 
> ![](https://i.imgur.com/zLUZ0ma.png)

A **differential drive robot** has:
1. **Two wheels** that can spin independently at different velocities.
2. An optional **caster wheel** for balance (usually at the back).

By controlling the velocities of the **left wheel** ($V_L$) and **right wheel** ($V_R$):
- If $V_L = V_R$, the robot moves straight forward.
- If $V_L < V_R$, the robot turns **left**.
- If $V_L > V_R$, the robot turns **right**.

#### B.1.2) Key Parameters: the Wheelbase and Wheel Radius

To model this robot, you need:
1. **Wheelbase ($L$):**
   - The distance between the two wheels.
   - Determines how tight the robot can turn.
2. **Wheel Radius ($R$):**
   - The size of the wheels.
   - Affects the relationship between wheel rotation and the robot's movement.

These parameters are straightforward to measure with tools like rulers.

![](https://i.imgur.com/lvrbK0l.png)

- - -
#### B.1.3) What are we going to control in this model? (States and Inputs)

1. **Inputs:**
   - $V_R$: Velocity of the right wheel.
   - $V_L$: Velocity of the left wheel.

![](https://i.imgur.com/QFnHnFf.png)

2. **States:**
   - **Position ($X, Y$):** Where the robot is in the environment.
   - **Orientation ($\phi$):** The direction the robot is facing.

![](https://i.imgur.com/oxwzhXz.png)

- - -
#### B.1.4) Mathematical Model of a Differential Drive Robot (Forward Kinematics)

The differential drive [[kinematic equations]] map $v_R$ and $v_L$ to the state changes $x$, $y$, $\phi$. 

![](https://i.imgur.com/9B6Ae5X.png)

These are represented as:
- $\dot{x}$: Change in the robot’s $X$-coordinate.
- $\dot{y}$: Change in the robot’s $Y$-coordinate.
- $\dot{\phi}$: Change in the robot’s orientation.

The equations are:
$$
\dot{x} = \frac{R}{2}(\omega_R + \omega_L)\cos(\phi)
$$
$$
\dot{y} = \frac{R}{2}(\omega_R + \omega_L)\sin(\phi)
$$
$$
\dot{\phi} = \frac{R}{L}(\omega_R - \omega_L)
$$

The linear velocities of the wheels are defined as:
$$
v_R = R \cdot \omega_R
$$
$$
v_L = R \cdot \omega_L
$$
Where:
- $R$: Radius of the wheel.
- $\omega_R$: Angular velocity of the right wheel.
- $\omega_L$: Angular velocity of the left wheel.

![|300](https://i.imgur.com/5xiVB2y.png)

Here are the equations rewritten with linear velocities $v_R$​ and $v_L$​ substituted in place of angular velocities:
$$
\dot{x} = \frac{1}{2}(v_R + v_L)\cos(\phi)
$$
$$
\dot{y} = \frac{1}{2}(v_R + v_L)\sin(\phi)
$$
$$
\dot{\phi} = \frac{1}{L}(v_R - v_L)
$$

> [!info] [[Forward Kinematics]]
> **Note**: To learn how these equations are obtained, read [[Chapter 3 - Wheeled Kinematics (by Paul Furgale)]]
>**Forward Kinematics**: 
>![](https://i.imgur.com/hEDJQ1o.png)
>**Differential Drive Model**: 
>![](https://i.imgur.com/dfxU3r5.png)

While the [[Forward Kinematics]] are very useful for implementation, this model is cumbersome for **designing controllers**.

To make **controller design** more intuitive, we will use a simpler model...

![](https://i.imgur.com/tVmAU39.png)

- - -
### B.2) Making Control Design Intuitive: using the Unicycle Model

To make controller design more intuitive, we use the **[[Unicycle Model]]**, which focuses on the robot’s **position** and **heading** rather than wheel velocities.

![](https://i.imgur.com/UTppxzS.png)

#### B.2.1) Inputs for the Unicycle Model

![](https://i.imgur.com/DupCUFq.png)

1. **Translational Velocity ($v$):**
   - How fast the robot is moving forward.
2. **Angular Velocity ($\omega$):**
   - How quickly the robot is turning.

These inputs are easier to understand and control:
- **$v$:** "Move forward at this speed."
- **$\omega$:** "Turn at this rate."

---
#### B.2.2) Unicycle Model Equations (Forward Kinematics)

The equations for the unicycle model are:
$$
\dot{x} = v\cos(\phi)
$$
$$
\dot{y} = v\sin(\phi)
$$
$$
\dot{\phi} = \omega
$$

![](https://i.imgur.com/5LSAeQG.png)

- - -
### B.3) Connecting the Two Models

While the unicycle model is ideal for design, the robot’s actual hardware uses $v_R$ and $v_L$. 

To bridge this gap:
![](https://i.imgur.com/gBlCF4t.png)

1. Derive relationships between $v$, $\omega$ and $v_R$, $v_L$:
	![](https://i.imgur.com/VampF48.png)

	![](https://i.imgur.com/UOd7qY0.png)


2. Solve the system of equations for $\omega_R$ and $\omega_L$:
   $$ \omega_R = \frac{2v + \omega L}{2R} $$
   $$ \omega_L = \frac{2v - \omega L}{2R} $$

These equations let you map designed velocities ($v, \omega$) to hardware commands ($\omega_R, \omega_L$).

![](https://i.imgur.com/XMMoWSs.png)

**We have a Model now. What’s Next?**
Now that we have a model to translate high-level commands into hardware instructions, the next step is understanding the robot's **environment**:
1. How does the robot perceive the world?
2. What sensors does it use to gather information?

Stay tuned as we explore **sensor models** and how robots interact with their surroundings.

- - -
## C) Odometry and Wheel Encoders in Differential Drive Robots (🎦 video  2.3)

> [!todo]- Odometry
> Video: [https://youtu.be/XbXhA4k7Ur8](https://youtu.be/XbXhA4k7Ur8)
><iframe width="560" height="315" src="https://www.youtube.com/embed/XbXhA4k7Ur8?si=sNNLc_Cm6xCHno82" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

### C.1) Why Do We Need Odometry?

To control a robot effectively, we need to know its **state**, which includes:
1. **Position ($x$, $y$):** Where the robot is.
2. **Orientation ($\phi$):** The direction the robot is facing.

![](https://i.imgur.com/BCM03Nz.png)

[[Odometry]] provides a means to estimate the **pose** (position + orientation) of the robot by using **sensors**.
- - -
### C.2) Types of Sensors for Odometry

1. **External Sensors:**
   - Measure external landmarks or signals.
   - Examples:
     - **Ultrasound, Infrared, Cameras, Laser Scanners:** Detect objects in the environment.
     - **GPS:** Provides global position (useful outdoors but not indoors).

*Example*: LiDAR
![|120](https://i.imgur.com/QqXLPNZ.png)
![|420](https://i.imgur.com/X7yFixv.png)

2. **Internal Sensors:**
   - Located within the robot.
   - Examples:
     - **Compass:** Measures orientation.
     - **Accelerometers and Gyroscopes:** Estimate position and orientation over time.
     - **Wheel Encoders:** Measure the rotation of the wheels to estimate distance traveled.

*Example*: Wheel Encoder
![|300](https://i.imgur.com/5UZhdUd.png)


> [!abstract]- #LearnMore about [[Odometry]]
> <iframe width="560" height="315" src="https://www.youtube.com/embed/LrsTBWf6Wsc?si=-mAP5d77y49YKlvz" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

> [!abstract]- #LearnMore about [[Rotary Encoders]]
>Video: [https://youtu.be/V1txmR8GXzE](https://youtu.be/V1txmR8GXzE "Compartir vínculo")
><iframe width="560" height="315" src="https://www.youtube.com/embed/V1txmR8GXzE?si=D2AcCVebhQVPX_Kl" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
>Video: 
><iframe width="560" height="315" src="https://www.youtube.com/embed/dTGITLnYAY0?si=KPsSFiS9bf22fcxJ" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

- - -  
#### C.2.1) Example: using Wheel Encoders for Odometry

Wheel encoders are a common method for [[odometry]] in **differential drive robots**. 

![|230](https://i.imgur.com/Keh0AEX.png)

![|230](https://i.imgur.com/vNyOcWF.png)

##### Step1) Calculate the Arc Lenght

They measure:
1. The **distance traveled** by each wheel:
   - **Left Wheel Distance ($D_L$):**
   - **Right Wheel Distance ($D_R$):**
   - $D_C$ represents the distance traveled by the center of the robot.
   
	![](https://i.imgur.com/XaQJ7pB.png)
	![](https://i.imgur.com/qElfs1S.png)
	**Note**: *Assumptions for Accuracy:*
	   - Each wheel follows a constant arc.
	   - Velocities ($V$ and $\omega$) are constant over short time intervals.

Based in the [[Unicycle Model]], for the controller we only care about the center of the Robot, 
![](https://i.imgur.com/BCM03Nz.png)

In other words, we only care about the arc length $D_C$

We can use the Arc Length Formula to calculate it, 
![](https://i.imgur.com/cySpPgL.png)

We can define $D_C$ to be the following, 
$$ D_C = \frac{D_L + D_R}{2} $$
	   ![](https://i.imgur.com/qElfs1S.png)
- - -
##### Step2) Derive Odometry Equations

To update the robot’s pose ($x$, $y$, $\phi$) 

![](https://i.imgur.com/BCM03Nz.png)

over a very small time interval Δt, we use:

1. **Position Updates:** 
   $$ x' = x + \Delta x $$
   $$ y' = y + \Delta y $$
   - assume $D_C$ to be so small, that we can consider it as straight line, 
	![|400](https://i.imgur.com/u7chKXU.png)

We get this approximation, 
  $$ x' = x + D_C \cos(\phi) $$
   $$ y' = y + D_C \sin(\phi) $$


2. **Orientation Update:**
$$ \phi' = \phi + \Delta \phi $$
from our Kinematic model, we know that, 

$$\Delta \phi = \frac{1}{L}(v_R - v_L) \Delta t $$
   - Where $L$ is the wheelbase (distance between the wheels).
   
We can define the velocities as follows, 
$$v_R = \frac{D_R}{\Delta t} $$
$$v_L = \frac{D_L}{\Delta t} $$
then we substitute in the equation, 
$$\Delta \phi = \frac{1}{L}(D_R - D_L) $$

And finally, we write the orientation update as, 
   $$ \phi' = \phi + \frac{D_R - D_L}{L} $$


*Summary*: 
![](https://i.imgur.com/s1ccyNP.png)

- - -
#### C.2.2) How Do We Compute the Wheels Displacement using the Encoder?

How Do We Compute $D_L$ and $D_R$?

1. **Tick Counts:**
   - Each wheel encoder has $N$ ticks per revolution (e.g., $2\pi$ radians = $N$ ticks).
   - Encoders provide a **total tick count**.
   ![](https://i.imgur.com/fEcoCPf.png)

2. **Change in Ticks in each Wheel in a small Time Interval:** 
$$ \Delta \text{ticks}_R = \text{New Tick Count}_R - \text{Old Tick Count}_R $$
$$ \Delta \text{ticks}_L = \text{New Tick Count}_L - \text{Old Tick Count}_L $$

3. **Distance Traveled by each Wheel:**
$$ D_R = \frac{2\pi R \cdot \Delta \text{ticks}_R}{N} $$
   $$ D_L = \frac{2\pi R \cdot \Delta \text{ticks}_L}{N} $$
   
   - Where $R$ is the radius of the wheel.
	**Note**: we are assuming the wheels do not drift when rolling!
	![](https://i.imgur.com/q8yLmR6.png)

Using these formulas, we can compute $D_L$ and $D_R$, then use the odometry equations to update: 
$x$, $y$, and $\phi$.

![](https://i.imgur.com/kpmWv3b.png)

![](https://i.imgur.com/FnbnBqZ.png)

![](https://i.imgur.com/EzfTOlY.png)

![](https://i.imgur.com/RSkjtu8.png)

- - -
### C.3) Challenges with Wheel Encoder Odometry (Drift!)

1. **Drift:**
   - Small errors accumulate over time, leading to significant inaccuracies.
   - Causes:
     - Wheel slippage (e.g., spinning without touching the ground).
     - Uneven surfaces.
   - Example: A robot may become confused about its position due to accumulated drift.

2. **Incomplete Information:**
   - Wheel encoders alone cannot account for all external factors (e.g., obstacles, inclines).

![](https://i.imgur.com/JGlGBJl.png)

 **Takeaways**:
- **Wheel encoders** are essential tools in robotics for estimating odometry.
- They are reliable over short distances but require additional sensors (e.g., cameras, GPS) for long-term accuracy.
- When using only encoders, always be mindful of drift and inaccuracies.

**Next Steps**
In upcoming modules, we will:
1. Explore **sensor fusion** techniques to combine data from multiple sensors.
2. Implement controllers that can adapt to the robot's perceived state.

- - - -
## D) Understanding Range Sensors and the Disc Abstraction (🎦 video 2.4)

> [!todo]- Sensors
> Video: [https://youtu.be/7_eJ_L-NYTg](https://youtu.be/7_eJ_L-NYTg)
><iframe width="560" height="315" src="https://www.youtube.com/embed/7_eJ_L-NYTg?si=dW7XLXVyS1jTuV23" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

### D.1) Why Do Robots Need Environmental Information?

In addition to knowing their pose ($x, y, \phi$), robots must understand their **environment**:
1. **Detect obstacles** and other objects.
2. **Localize themselves** within the world.

This is achieved using **sensors**, which we will abstract for simplicity.

![](https://i.imgur.com/cGFrgJI.png)

- - -
### D.2) Types of Sensors Used For Environmental Information

1. **External Sensors:**
   - Gather information about the world.
   - Examples:
     - **Range Sensors:**
       - **Infrared, Ultrasonic, LIDAR (Laser Scanners):** Measure distances to obstacles.
     - **Vision Sensors:** Cameras that capture images or video.
     - **Tactile Sensors:** Detect physical contact (e.g., bumpers).
     - **GPS:** Provides global positioning (not suitable indoors).

2. **Internal Sensors:**
   - Provide data about the robot’s internal state.
   - Examples:
     - **Wheel Encoders:** Measure wheel rotation to estimate movement.
     - **Inertial Measurement Units (IMUs):** Include accelerometers and gyroscopes for motion detection.

- - -
#### D.2.1) External Sensors: Range Sensor Skirt

**What is a Sensor Skirt?**
A **range sensor skirt** is a collection of range sensors arranged around the robot. 

![](https://i.imgur.com/QPqvZks.png)

These sensors measure:
- **Distance ($D$):** To obstacles.
- **Direction ($\theta$):** Relative to the robot's coordinate frame.

**Examples of Range Sensors**:
- **Infrared Sensors:** Detect proximity.
- **Ultrasonic Sensors:** Use sound waves to measure distance.
- **LIDAR (Laser Scanners):** Create precise maps of surroundings.

- - -
### D.3) The Disc Abstraction (Simple Sensor Model)

**Simplifying the Sensor Model**
Instead of modeling individual sensors, we assume:
1. The robot has a **circular detection area** (a **disc**) around it.
	![](https://i.imgur.com/8kmGyNK.png)

2. Obstacles within the disc are detected with:
   - **Distance ($d$):** To the obstacle.
   - **Angle ($\theta$):** Relative to the *robot’s $x$-axis*.
	![](https://i.imgur.com/7WXnajs.png)

**Key Assumptions**
1. The robot’s **coordinate system** is centered at its position ($x, y$).
2. The angle $\theta$ is measured relative to the robot’s **heading** ($\phi$).

	![](https://i.imgur.com/PU7QAHH.png)

- - -
#### D.3.1) Example: Calculating Obstacle Positions

If the robot knows its pose ($x, y, \phi$) and the position of obstacles in its local frame, it can compute the **global position** of obstacles:

![](https://i.imgur.com/hj4DAdN.png)

**Example**: *Global Obstacle Position*
For an obstacle at a distance $d_1$ and angle $\phi_1$:
![](https://i.imgur.com/GDNvUqZ.png)

- - - 
#### D.3.2) Example: Applications of the Disc Abstraction (Rendezvous Problem)

**Rendezvous Problem**: 
Robots must meet at a common location without communication. 

Using the **disc abstraction**:
1. Each robot:
   - Detects neighbors within its disc.
   - Computes the **center of gravity (CoG)** of neighbors.
   - Moves toward the CoG.
2. Result: Robots converge to the same point.
	![](https://i.imgur.com/MvVaM0F.png)

**Behavior**
- Robots adjust their position iteratively.
- Each step brings them closer to the rendezvous point.

- - -
### D.4) Summary and Next Steps

**Summary: 
1. **Robot Models:**
   - Differential drive models.
   - Unicycle models.

2. **Odometry:**
   - Uses wheel encoders to estimate position.

3. **Environmental Awareness:**
   - Sensors provide distance and direction to obstacles.
   - The **disc abstraction** simplifies sensor modeling.

**Next Steps**:
Now that we have:
1. A robot model.
2. A method to estimate pose.
3. An abstraction for environmental sensing.

We can begin designing controllers that use this information to navigate and interact with the environment effectively.

- - -- 
## E) Behavior-Based Robotics (🎦 video 2.5)

> [!todo]- Behavior-Based Robotics
> Video: [https://youtu.be/WRyVy576olM](https://youtu.be/WRyVy576olM)
><iframe width="560" height="315" src="https://www.youtube.com/embed/WRyVy576olM?si=t0bwhXaToB_4ks98" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

### E.1) Why Over-Planning Doesn't Work for Dynamic Worlds

- In dynamic and unknown environments:
  - Over-planning becomes computationally expensive and ineffective.
  - The world might not match assumptions, rendering the "optimal" plan useless.

Example: **Industrial Robots vs. Exploratory Robots**

  - **Industrial Robots:** Operate in controlled environments (e.g., welding the same spot 10,000 times daily). Over-planning is justified.
	  ![](https://i.imgur.com/2oNeePL.png)

  - **Exploratory Robots:** Must adapt to unpredictable surroundings.
	  ![](https://i.imgur.com/Y9xMX9E.png)

- - - 
### E.2) Behavior-Based Control: Designing Behaviors for Dynamic Environments

Instead of over-planning:
1. Develop a **library of useful behaviors**, such as:
   - **Go to Goal:** Drive towards a target.
   - **Avoid Obstacles:** Reactively steer clear of obstacles.
   - **Other Behaviors:** Follow walls, track moving objects, etc.
2. Switch between behaviors dynamically based on the environment:
   - Example: Detecting a power outlet when low on battery switches to a "Recharge" behavior.

- - -
### E.3) Example: Designing a Behavior: Go to Goal

![](https://i.imgur.com/qGmyYrf.png)

#### E.3.1) Robot Dynamics: Constant Speed Differential Drive Robot Model

**Problem Setup**
- **Robot Type:** Differential Drive Robot.
- **Assumption:** Constant velocity ($v_0$), only steering ($\omega$) can be controlled.

- **Goal:** Steer the robot to align with the desired heading ($\phi_d$).
![](https://i.imgur.com/JcT3JBu.png)

 **Constant Speed Differential Drive Robot Model**
![](https://i.imgur.com/GDSPGrI.png)
 **Note**:  Heading Dynamics: The robot's change in heading ($\dot{\phi}$) is controlled by angular velocity ($\omega$).
*  $\dot{\phi} = \omega$

So, our Inputs are:
   - Desired heading: $\phi_d$.
   - Current heading: $\phi$.

*How can we control $\omega$ ?*
![](https://i.imgur.com/XdJIT3m.png)

 **Error Calculation**: Define the error: $$ e = \phi_d - \phi $$
- This represents the difference between the desired heading and the robot's current heading.
- We could try to use a [[PID Controller]], we have all that we need. 
	![](https://i.imgur.com/ZJjeSwF.png)

- - -
#### E.3.2) Control Design: PID Regulator
The angular velocity ($\omega$) is computed as:
- $$ \omega = K_p e + K_i \int e \, dt + K_d \frac{de}{dt} $$
Where:
1. **$K_p$ (Proportional Gain):**
   - Reacts to the current error.
   - Larger $K_p$ means faster response but risks oscillations.
2. **$K_i$ (Integral Gain):**
   - Accumulates past errors to reduce steady-state error.
   - Large $K_i$ can also cause oscillations.
3. **$K_d$ (Derivative Gain):**
   - Reacts to the rate of change of error, improving responsiveness.
   - Can amplify noise.

![](https://i.imgur.com/9MAKNyc.png)

- - -
#### E.3.3) Caution: Handling Angle Wrapping (using atan2())

**The Issue**
- Angles are cyclical:
  - Example: $\phi_d = 0$ radians, $\phi = 100\pi$ radians. 
  - $e = -100\pi$, but $100\pi \equiv 0$ radians. The actual error should be $0$.
	![](https://i.imgur.com/cugKN4M.png)
- Large errors may cause instability or incorrect behavior.

 **The Solution**
- Ensure $e$ is always between $-\pi$ and $\pi$:
  - Use `atan2` (available in most programming languages like Python, C++, Java, etc.).
  $$ e' = \text{atan2}(\sin(e), \cos(e)) $$
We are basically doing this, 

![](https://i.imgur.com/DKLhD8f.png)

but `atan2(x,y)` makes sure that we do not loose information about the sign due to the division in `atan(x)`.  And its result is always between $-\pi$ and $\pi$:

> [!abstract]- #LearnMore about [[atan2]]
> *Read more in*: [[ℹ️ Robótica Industrial - ITESM (MOC)]]
>* [[🤖 Robotics Notes/Others/Robotica Industrial - ITESM (Aceves)/Tema 2 - Representación espacial de objetos]]
>
>- - - -
![](https://i.imgur.com/N3UQmLd.png)
*Gráfica*:
![|500](https://i.imgur.com/AerH7Q1.png)
>
> <iframe width="560" height="315" src="https://www.youtube.com/embed/XOk0aGwZYn8?si=MunVdlWaEwwSbLHT" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

- - -
#### E.3.4) Conclusion: Behavior Go to Goal accomplished with a PID and atan2

The robot must steer to align with the direction of the goal.
1. **Dynamics:**
   - $$ \omega = K_p e' + K_i \int e' \, dt + K_d \frac{de'}{dt} $$
   - $e'$ ensures the error is within $[-\pi, \pi]$.

2. **Key Considerations:**
   - Use PID control for smooth alignment.
   - Handle angles correctly with wrapping.

Video: [https://youtu.be/4Y7zG48uHRo](https://youtu.be/4Y7zG48uHRo)
<iframe width="560" height="315" src="https://www.youtube.com/embed/4Y7zG48uHRo?si=IgGcsUu19S6f_ajy" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

- - -
### E.4) Combining Behaviors (Go to Goal + Avoid Obstacles)

![](https://i.imgur.com/0UUcI7w.png)

To navigate effectively, the robot needs multiple behaviors:
1. **Go to Goal:** Drives toward a target location.
2. **Avoid Obstacles:** Reacts dynamically to obstacles.
3. Additional behaviors as needed.

 **Next Steps**
1. Develop controllers for individual behaviors.
2. Test behaviors in simulated and real environments.
3. Combine behaviors dynamically for robust navigation.

- - -
## F) Designing the "Go to Goal" Behavior (🎦 video 2.6)

> [!todo]- Go-to-Goal
> Video: [https://youtu.be/Lgy92yXiyqQ](https://youtu.be/Lgy92yXiyqQ)
><iframe width="560" height="315" src="https://www.youtube.com/embed/Lgy92yXiyqQ?si=m9cjSZmN5fbodeKs" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

### F.1) Overview: Combining Behaviors (Go to Goal + Avoid Obstacles)

To move a robot from Point A to Point B,

![](https://i.imgur.com/0UUcI7w.png)

we need:
1. A **Go to Goal** behavior to steer the robot toward the target.
2. Possibly an **Avoid Obstacle** behavior for dynamic environments.

For a differential drive robot modeled as a **unicycle**:
- **Velocity ($v_0$)** is constant.
- **Control Input ($\omega$):** Used to adjust the robot's heading.

![](https://i.imgur.com/sjifI6C.png)

- - -
### F.2) Error and Controller Design

#### F.2.1) Recap: using atan2 to wrap the error

**Error Definition**
The **error ($e$)** is defined as the difference between the desired heading ($\phi_d$) and the current heading ($\phi$):
- $$ e = \phi_d - \phi $$

**Handling Angles**
Since $e$ represents an angle, it must be kept within $[-\pi, \pi]$. Use the `atan2` function to wrap the error:
- $$ e = \text{atan2}(\sin(e), \cos(e)) $$
#### F.2.2) Calculate the Desired Heading based on the Goal

 **Desired Heading**
The desired heading ($\phi_d$) is calculated using the robot's current position $(x, y)$ and the goal position $(x_{\text{goal}}, y_{\text{goal}})$:

![](https://i.imgur.com/pd3XNYQ.png)

Then our controller would look something like this: 


- - -
### F.3) Example: Proportional Controller Implementation (Go-to-Goal)

Using a **Proportional Controller**:
- $$ \omega = K_p e $$
Where:
- $K_p$: Proportional gain.
- $e$: Error (wrapped using `atan2`).

**Implementation Steps**
1. Calculate $\phi_d$ using the position of the robot and the goal.
2. Compute the error $e = \phi_d - \phi$.
3. Wrap $e$ using the `atan2` function.
4. Use the controller to compute $\omega$.

![](https://i.imgur.com/f7t38ue.png)

- - -
#### F.3.1) Attempts and Insights (Go to Goal)

**Attempt 1: Forgetting Angle Wrapping**
- **Problem:** Without wrapping $e$ to $[-\pi, \pi]$, the robot becomes unstable.
- **Result:** Erratic behavior when $\phi$ or $\phi_d$ is outside the expected range.
	![](https://i.imgur.com/614nG68.png)
	*Missing...*
	![](https://i.imgur.com/S7ROXew.png)

**Attempt 2: Low Gain ($K_p$ Too Small)**
- **Problem:** The robot turns too slowly, leading to spiraling behavior.
- **Observation:** Higher speeds require larger $K_p$ to turn effectively.
	![](https://i.imgur.com/ylDtVPa.png)

 **Attempt 3: Adjusted Gain ($K_p$ Increased)**
- **Fix:** Increase $K_p$ to make the robot turn faster.
- **Ensure:** Wrap $e$ using the `atan2` function to keep the angles manageable.
- **Result:** Smooth movement toward the goal with the proportional controller.
	![](https://i.imgur.com/VrEsNaf.png)

- - -
### F.4) Demo: Behavior in Action

This approach was used in a competition:
1. Robots moved toward the goal using the **Go to Goal** behavior.
2. A simple **Proportional Controller** ($\omega = K_p e$) was sufficient to handle the heading adjustments.
3. Success depended on properly tuned $K_p$ and accurate handling of angles.

![](https://i.imgur.com/1X7YS91.png)

- - -
### F.5) Key Takeaways

1. Always handle angles carefully by wrapping them to $[-\pi, \pi]$.
2. The proportional gain ($K_p$) significantly impacts the robot’s ability to reach the goal.
3. This approach is simple yet effective, especially when combined with additional behaviors like **Avoid Obstacle**.

- - -
## G) The GRITS Simulator (Tuning Parameters in Matlab) (🎦 video 2.7)

> [!todo]- The GRITS Simulator
> Video: [https://youtu.be/sJDfFgt3MrM](https://youtu.be/sJDfFgt3MrM "Compartir vínculo")
><iframe width="560" height="315" src="https://www.youtube.com/embed/sJDfFgt3MrM?si=5cE4ogX9Hrzo8jjI" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

### G.1) Overview: Tuning Parameters for Control Design

In control design, parameter tuning is a crucial step. Parameters like those in a PID controller are typically adjusted through **testing and simulation**. 

Here, we focus on:
1. Simulating the **Go to Goal** behavior.
2. Using a PID regulator for heading control.
3. Iteratively tuning the parameters to achieve desirable performance.

- - -
### G.2) Matlab Simulation Setup

![](https://i.imgur.com/HIJiWAE.png)

**Robot and Environment**
- **Robot Model:** Capira 3 differential drive mobile robot.
- **Sensors:**
  - Infrared range sensors for obstacle detection.
  - Wheel encoders for odometry (to estimate position and orientation).
- **Simulator:** A MATLAB-based tool, downloadable as:
  - A **standalone executable** for easy interaction.
  - A **MATLAB package** for customizations.

 **Initial Goal**
- **Robot Start Position:** Arbitrary initial heading.
- **Goal Position:** $(-1, 1)$.
- The task is to navigate to the goal using a **PID controller**.

- - -
#### G.2.1) Initial Control Parameters

- **Proportional Gain (P):** $K_p = 10$
- **Integral Gain (I):** $K_i = 10$
- **Derivative Gain (D):** $K_d = 0$

**Observations**
1. The robot’s **actual heading** (blue line) overshot the **desired heading** (red dotted line).
2. Although the robot eventually stabilized, the overshoot indicated **poor control performance**.

![](https://i.imgur.com/vc6tspg.png)

- - -
#### G.2.2) Refining Control Parameters

**Adjustments**
1. **Reduce Integral Gain:** The high $K_i = 10$ was unnecessary, as precision was not a priority.
   - Set $K_i = 0$ to eliminate overshoot caused by integral windup.
2. **Keep P and D Gains:**
   - $K_p = 10$: Maintains responsiveness.
   - $K_d = 0$: No derivative action for simplicity.

**Simulation Results**
- The updated controller eliminated overshoot.
- **Desired Heading** and **Actual Heading** matched more closely.
- The robot reached the goal efficiently, confirming the parameters were functional.

![](https://i.imgur.com/xOMZy6b.png)

- - -
### G.3) Real Robot Implementation

**Hardware Setup**
- **Robot:** Capira 3 differential drive mobile robot.
- **Sensors:** Wheel encoders for odometry.
- **Goal Location:** A turquoise point in the environment.

**Controller Parameters**
- Same as in the final simulation:
  - $K_p = 10$, $K_i = 0$, $K_d = 0$.

 **Results**
- The robot executed a smooth turn with minimal oscillation.
- Successfully navigated to the goal with stable performance.
- The real-world test confirmed the simulation results.

![](https://i.imgur.com/nvv9Y7Q.png)

![](https://i.imgur.com/RlHakDR.png)

- - -
### G.4) Key Takeaways: Simulation

1. **Simulation First:** Simulations are invaluable for testing and refining control designs before deployment.
2. **Parameter Tuning:** 
   - Excessive $K_i$ can lead to overshoot. Reduce it unless precise tracking is essential.
   - Start with simple controllers (e.g., pure proportional) before introducing complexity.
3. **Real-World Validation:** Always test controllers on actual hardware to confirm performance in dynamic conditions.

- - -
## H) Introduction to Obstacle Avoidance Behaviors and Arbitration Mechanisms (🎦 video 2.8)

> [!todo]- Obstacle Avoidance
> Video: [https://youtu.be/bsdBFHMSI2E](https://youtu.be/bsdBFHMSI2E)
><iframe width="560" height="315" src="https://www.youtube.com/embed/bsdBFHMSI2E?si=I5jPejcfEJYhuGWZ" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

### H.1) Introduction: Obstacle Avoidance

- **Dynamic Duo of Robotics:** Most mobile robots require two fundamental behaviors:
  1. **Go to Goal:** Drives the robot towards a specified target.
  2. **Obstacle Avoidance:** Prevents the robot from colliding with obstacles.

- While **Go to Goal** has a straightforward direction, obstacle avoidance involves multiple possibilities:
  - Pure avoidance.
  - Combining avoidance with goal direction.
  - Blending both behaviors.

- - -
### H.2) Model Setup: Encountering Obstacles

**Scenario**
- **Robot:** Represented as a blue ball.
- **Obstacle:** Represented as a red object at position $x_{\text{obs}}, y_{\text{obs}}$.
- **Goal:** Represented as a yellow object at position $x_{\text{goal}}, y_{\text{goal}}$.

![](https://i.imgur.com/q7Out4s.png)

**Known Quantities**
- The robot’s position: $x, y$.
- The obstacle's position: $x_{\text{obs}}, y_{\text{obs}}$.
- The goal's position: $x_{\text{goal}}, y_{\text{goal}}$.

- - - -
#### H.2.1) Behavior Definitions: Obstacle Avoidance Directions

**Obstacle Avoidance Directions**:

1. **Pure Avoidance (Skittish/Paranoid):**
   - Move directly away from the obstacle.
   - Desired heading:
     $$
     \phi_{\text{avoid}} = \phi_{\text{obs}} + \pi
     $$
   - Here:
     $$
     \phi_{\text{obs}} = \arctan\left(\frac{y_{\text{obs}} - y}{x_{\text{obs}} - x}\right)
     $$
   - Adding ( $\pi$ ) ensures the robot moves in the opposite direction of the obstacle.

![](https://i.imgur.com/nZKzyZW.png)

2. **Perpendicular Avoidance:**
   - Move perpendicular to the obstacle direction:
     $$
     \phi_{\text{perp}} = \phi_{\text{obs}} \pm \frac{\pi}{2}
     $$

![](https://i.imgur.com/tT1jfrX.png)

   - **Choice of Direction:** Depends on the goal:
     - $-\frac{\pi}{2}$: Moves closer to the goal.
     - $+\frac{\pi}{2}$: Moves further from the goal.

![](https://i.imgur.com/7oVFJ3H.png)


3. **Pure Go to Goal:**
   - Ignore the obstacle entirely and head directly to the goal:
     $$
     \phi_{\text{goal}} = \arctan\left(\frac{y_{\text{goal}} - y}{x_{\text{goal}} - x}\right)
     $$

![](https://i.imgur.com/hjoCtV2.png)

4. **Blended Approach:**
   - Combine goal-seeking with obstacle avoidance to generate a desired heading:
     $$
     \phi_{\text{blended}} = w_1 \cdot \phi_{\text{goal}} + w_2 \cdot \phi_{\text{avoid}}
     $$
   - Weights ( $w_1$ ) and ( $w_2$ ) determine the influence of each behavior.

![](https://i.imgur.com/Wff7F7T.png)

- - -
### H.3) Arbitration Mechanisms

When combining **Go to Goal** and **Obstacle Avoidance**, two approaches exist:

1. **Winner Takes All (Hard Switch):**
   - Switch between behaviors based on the situation:
     - Use **Go to Goal** when no obstacles are nearby.
     - Use **Obstacle Avoidance** when close to an obstacle.

   **Advantages:**
   - Simpler analysis.
   - Each behavior can be designed independently.

   **Disadvantages:**
   - Sudden switches can lead to inefficient or unnatural movements.

2. **Blended Behaviors:**
   - Continuously combine behaviors to produce smooth transitions.
   - Example:
     - Steer slightly away from an obstacle while maintaining progress toward the goal.

   **Advantages:**
   - Smoother trajectories.
   - More natural behavior.

   **Disadvantages:**
   - More complex to analyze and design.

- - -
### H.4) Key Takeaways: Arbitration Mechanisms

1. **Flexibility in Design:**
   - There is no single correct way to handle obstacle avoidance. The choice depends on the application and environment.
2. **Analysis vs. Performance:**
   - **Hard Switches:** Easier to analyze but may reduce performance.
   - **Blended Behaviors:** Improve performance but complicate analysis.
3. **Future Focus:**
   - Module 3 will revisit the behaviors and refine them using **linear systems theory** for a more systematic and formal design.

 **Conclusion**
The combination of **Go to Goal** and **Obstacle Avoidance** forms the foundation for mobile robot navigation. Understanding and implementing arbitration mechanisms is critical for ensuring smooth and efficient robot movement.

- - - 
## I) Glue Lecture 2 - Robot Models and Feedback Control (🎦 video 2.9)

Video: [https://youtu.be/-7erKJdb-6o](https://youtu.be/-7erKJdb-6o "Compartir vínculo")
<iframe width="560" height="315" src="https://www.youtube.com/embed/-7erKJdb-6o?si=BTrb5qPtsQXcl_Jv" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

### I.1) Key Topics: Module 2

1. **Differential Drive Model vs. Simplified Model**
2. **Mapping Between Models**
3. **Importance of Feedback Control**
4. **Odometry and Wheel Encoders**
5. **Practical Example**

### I.2) Differential Drive vs. Simplified Model

#### I.2.1) Differential Drive Model

- Used for **implementing controllers** on a robot.
- Inputs: Angular velocities of the wheels:
  - Right wheel: $\omega_R$
  - Left wheel: $\omega_L$
- Based on the actual physical constraints of the robot.

![](https://i.imgur.com/eR6q0ex.png)

#### I.2.2) Simplified Model (Unicycle Model)

- Used for **designing controllers**.
- Inputs:
  - $V$: Translational (linear) velocity.
  - $\omega$: Angular velocity.
- Easier to design controllers using this abstraction.

![](https://i.imgur.com/BCM03Nz.png)

- - -
### I.3) Mapping Between Models

To convert from $V$ and $\omega$ to $\omega_R$ and $\omega_L$, use:

![](https://i.imgur.com/XMMoWSs.png)

**Example: Spinning in Place**  
![](https://i.imgur.com/3W3ynjx.png)

- $V = 0$, $\omega = C$ (constant angular velocity):
  - $V_R = \frac{C L}{2R}$
  - $V_L = -\frac{C L}{2R}$
- Interpretation:
  - Right wheel moves forward, left wheel moves backward at equal magnitude.
  - Result: The robot spins in place.

![](https://i.imgur.com/P84tvej.png)

- - -
### I.4) Importance of Feedback Control

#### I.4.1) Why Not Use a Perfect Model? (Open-Loop Systems)

![](https://i.imgur.com/KuGDhqU.png)

- Real-world issues such as:
  - Friction.
  - Encoder inaccuracies.
  - External disturbances (e.g., someone kicks the robot).
- Without feedback, errors accumulate:
  - The robot veers off course.
  - No correction mechanism.

#### I.4.2) Key Concept: Feedback Control (Closed-Loop-Systems)

![](https://i.imgur.com/s38f9n7.png)

![](https://i.imgur.com/RPUOpEI.png)

- Feedback provides information about the robot’s actual position and orientation.
- Essential for minimizing error between the desired and actual state.

**Relation to PID Control**:
- Feedback is used to compute the **error**:
  - $e = \text{desired state} - \text{current state}$
- Controllers like P, PI, and PID regulate this error.

- - -
### I.5) Odometry and Wheel Encoders

**How Wheel Encoders Work**
- Encoders measure the **ticks** of each wheel:
  - Total ticks per revolution: $N$
  - Distance per tick: $\frac{2\pi R}{N}$
- Distance moved by each wheel:
  - $D_L = \frac{2\pi R}{N} \cdot \Delta \text{ticks}_L$
  - $D_R = \frac{2\pi R}{N} \cdot \Delta \text{ticks}_R$

**Updating Robot’s State**
Using odometry equations:
- $X' = X + D_C \cos(\phi)$
- $Y' = Y + D_C \sin(\phi)$
- $\phi' = \phi + \frac{D_R - D_L}{L}$
Where:
- $D_C = \frac{D_L + D_R}{2}$ (distance moved by the center of the robot).

-- -
#### I.5.1) Practical Example: Odometry

![](https://i.imgur.com/OnaDchi.png)

**Scenario**
- **Initial Position:** $(X, Y, \phi) = (0, 0, 0)$
- **After 0.1 seconds:**
  - Right wheel: 10 ticks.
  - Left wheel: 6 ticks.
  - Wheel radius: $R = 0.05$ m.
  - Total ticks per revolution: $N = 360$.
  - Wheelbase: $L = 0.3$ m.


![](https://i.imgur.com/M0atjei.png)

 **Steps**
1. **Calculate distances moved by wheels**:
   - $D_R = \frac{2\pi \cdot 0.05}{360} \cdot 10$
   - $D_L = \frac{2\pi \cdot 0.05}{360} \cdot 6$

2. **Compute center distance**:
   - $D_C = \frac{D_L + D_R}{2}$

3. **Update state using odometry equations**:
   - $X' = X + D_C \cos(\phi)$
   - $Y' = Y + D_C \sin(\phi)$
   - $\phi' = \phi + \frac{D_R - D_L}{L}$

![](https://i.imgur.com/w5fAIJN.png)

- - -
### I.6) Key Takeaway: Why Use Encoders Instead of Perfect Models?

- Real-world deviations (e.g., friction, slippage) mean the robot doesn’t always follow the theoretical model.
- Encoders provide **feedback** to correct for these deviations and ensure accurate positioning.

- - - - 
- - - - -
## J) Programming & Simulation (🎦 video 2.10)

Video: [https://youtu.be/tjnCFrzdcO4](https://youtu.be/tjnCFrzdcO4)
<iframe width="560" height="315" src="https://www.youtube.com/embed/tjnCFrzdcO4?si=newDHdYcqbg8ye5b" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

This week’s assignments involve:
1. **Transforming unicycle dynamics** to differential drive dynamics.
2. **Implementing odometry** to estimate the robot's position and orientation.
3. **Utilizing infrared sensors** to measure distances to obstacles.

![](https://i.imgur.com/0yvPLBa.png)

- - -
### J.1) Simulator Structure

**Quick Bot Overview**:
- **Drive Type**: Two-wheel differential drive.
    - Each wheel is controlled by an independent motor.
- **Sensors**:
    - **Wheel encoders**:
        - Measure the distance traveled by each wheel.
        - Resolution: 32 ticks per revolution.
    - **Infrared sensors**:
        - Detect obstacles within 4 to 30 cm.
        - Return voltage corresponding to distance.

![](https://i.imgur.com/6LoYWOZ.png)

The simulation involves several components working together at every time step:
1. **Timer Object inside the Simulator**:
    - Calls the `execute` function in the **Supervisor**.
2. **Supervisor (decision maker)**:
    - Gathers sensor information from the robot (IR, Ticks).
    - Selects a controller and sends sensor data, along with the robot's estimated position and orientation, to the controller (Inputs).
    - Updates the robot’s position and orientation estimate.
3. **Controller**:
    - Computes linear and angular velocities (v,w).
    - Converts these velocities to left and right wheel speeds (vel_r, vel_l).
4. **Robot**:
    - Receives wheel speed commands from the controller.

![](https://i.imgur.com/b2Rc3XG.png)

- - -
### J.2) Assignment Breakdown

#### Part 1: Differential Drive Dynamics

**Task**: Convert linear and angular velocities to left and right wheel speeds.

![](https://i.imgur.com/XMMoWSs.png)

**Implementation**:
- Function: `uni_to_diff` in `DifferentialDrive.m`.
![](https://i.imgur.com/YvsCgIk.png)
- Inputs:
	- Linear velocity ($v$).
	- Angular velocity ($\omega$).
- Outputs:
	- Left wheel speed.
	- Right wheel speed.

**Skeleton Code**:
	- Provides `R` (wheel radius) and `L` (distance between wheels).
	- Use these to calculate the required speeds.
![](https://i.imgur.com/XaJIqtC.png)

#### Part 2: Odometry

 **Task**:  Estimate the robot's position and orientation using wheel encoder data.

![](https://i.imgur.com/M0atjei.png)

 **Implementation**:
- Function: `update_odometry` in `QBSupervisor.m`.
![](https://i.imgur.com/eticADa.png)

![](https://i.imgur.com/rx4Lluv.png)

- Steps:
	1. Retrieve **current wheel encoder ticks**.
	2. Recall **previous wheel encoder ticks**.
	3. Retrieve the **current position and orientation estimate**.
	4. Use constants:
		- `R` (wheel radius).
		- `L` (distance between wheels).
		- Meters per encoder tick.
	5. Calculate:
		- $\Delta x$, $\Delta y$ (change in position).
		- $\Delta \theta$ (change in orientation).
	6. Update the robot’s position and orientation.
	7. Save the current tick count for the next iteration.

#### Part 3: Infrared Sensor Distance Conversion

**Task**:  Convert sensor readings to distances.

*Note*: non linear function, 
![](https://i.imgur.com/8GXHGZA.png)

![](https://i.imgur.com/KRNhwxO.png)

 **Implementation**:
- Function: `get_ir_distances` in `QuickBot.m`.

![](https://i.imgur.com/ILsMr8k.png)

- Steps:
	1. Convert integer sensor readings (200–1375) to voltage.
		- Formula: $\text{voltage} = \frac{\text{sensor reading}}{1000} \times 2$.
	2. Use MATLAB’s `polyfit` function to fit a fifth-order polynomial to the sensor data.
	3. Use `polyval` with the polynomial coefficients to convert voltage to distance (in meters).
- Sensor readings range from 0.4 to 2.75 V, corresponding to 4–30 cm.

![](https://i.imgur.com/xdW0vZm.png)

- - -
### J.3) Testing and Debugging

- **Controller Provided**: A `Go-to-Angle` controller (proportional regulator).
    - Drives the robot to a specified angle.
    - Angle is set in the `QBSupervisor.m` constructor.
![](https://i.imgur.com/GkrUuSR.png)

- Example:
	- Default angle: $\frac{\pi}{4}$ (45°).
	- Robot drives at 45° relative to the x-axis until it collides with an obstacle.

![](https://i.imgur.com/9MtmwVU.png)

**Example Simulation:**
![](https://i.imgur.com/yhRqE5H.png)

**Tips for Success**:
1. **Read the Manual**:
    - Refer to Week 2’s section in the manual for detailed guidance.
2. **Use Debugging Tools**:
    - Enable and add `fprintf` statements in the provided code to monitor intermediate values like position estimates.
3. **Visual Validation**:
    - Observe the robot's movement in the simulator to ensure it behaves as expected.

- - -- 
- - - -
## K) Hardware Notes (🎦 video 2.11)

Video: [https://youtu.be/16RsgdwjROE](https://youtu.be/16RsgdwjROE)
<iframe width="560" height="315" src="https://www.youtube.com/embed/16RsgdwjROE?si=ajfS0FFR5GWEIGyW" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

- - - -

[[Module 1 - Introduction to Controls and Dynamical Models|🔙 Previous Part]] | [[Module 3 - Introduction to Linear State-Space Control Theory|Next Part 🔜]]

[[ℹ️ Control Of Mobile Robots by GeorgiaTech (MOC)| ↩️ Go Back]]

- - -
## Z) 🗃️ Glossary

```dataview
TABLE Definition
FROM "- VAULT GLOSSARY 🗃️"
WHERE contains(file.inlinks.file.name, this.file.name)
SORT file.name ASC

```

```dataview
TABLE without id out AS "Uncreated files", file.link as "Origin Note"
FLATTEN file.outlinks as out
WHERE !(out.file) AND !contains(meta(out).path, "/") and file.name = this.file.name
SORT out ASC

```

