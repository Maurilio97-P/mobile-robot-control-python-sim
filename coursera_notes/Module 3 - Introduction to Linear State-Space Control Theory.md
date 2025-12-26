---
type: module
---
![](https://i.imgur.com/pb2N7J7.png)

#Physics #Engineering #Robotics #Control_Theory #Linear_Algebra #Math 

[[Module 3 - Introduction to Linear State-Space Control Theory|🔙 Previous Part]] | [[Module 4 - Linear State-Space Control Design (with Pole Placement and Observers)|Next Part 🔜]]

[[ℹ️ Control Of Mobile Robots by GeorgiaTech (MOC)| ↩️ Go Back]]

**Table of Contents:**
```toc 
```

- - - 
## A) Introduction to Linear Systems and State-Space Representation (🎦 video 3.1)

> [!todo]- A Simple Robot
> Video: [https://youtu.be/kQNUpNh6nBc](https://youtu.be/kQNUpNh6nBc)
><iframe width="560" height="315" src="https://www.youtube.com/embed/kQNUpNh6nBc?si=IS-UPjr8L7jD73SZ" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

### A.1) Goals of this Module: Linear Systems Overview

This module focuses on:
- Systematic design choices.
- Modeling systems with **[[linear systems]]** for compact and general representations.
	![](https://i.imgur.com/tIJEH3w.png)

> [!abstract]- #LearnMore about [[Linear Systems]]
> * **System:** it is something that changes over time.
>
>![](https://i.imgur.com/xAztTKw.png)
>- - -- 
>*Read more*: https://www.dspguide.com/ch5/2.htm
>![](https://i.imgur.com/BCQs8o0.png)
>![](https://i.imgur.com/j9hhLrY.png)
>![](https://i.imgur.com/eN5bgtI.png)
>
>
>
> Video: https://youtu.be/55tkSyw-qxQ?si=RgOvDBueaL2fh5LI
> <iframe width="560" height="315" src="https://www.youtube.com/embed/55tkSyw-qxQ?si=E5tmJ4o0zA-O61xa" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

**Key Objectives**:
1. Develop a model that is:
   - **Rich**: Captures robotic system behavior.
   - **Manageable**: Simple enough for practical use.
2. Use **linear systems** for general and effective modeling.
	- **Linear Systems**: Represent dynamic systems compactly and effectively.
	- Transition from specific systems (e.g., point masses) to **state-space representations**.

- - - 
### A.2) Point Mass Dynamics (A Simple Robot)

#### A.2.1) Initial Representation: using derivatives to model our System

![](https://i.imgur.com/geBLvoz.png)

- **Robot Position**: $p$
- **Control Input**: $u$
- **Acceleration**: $\ddot{p} = u$

#### A.2.2) State-Space Transformation

1. Define state variables:
   - $x_1 = p$ (position).
   - $x_2 = \dot{p}$ (velocity).
2. Dynamics of state variables:
![](https://i.imgur.com/gBfcNTS.png)

Now we can rewrite our model, in **State-Space Form**:

- State vector (position and velocity): 
  $$
  x = \begin{bmatrix} x_1 \\ x_2 \end{bmatrix}
  $$
- Dynamics in vector form:
  $$
  \dot{x} = \begin{bmatrix} \dot{x}_1 \\ \dot{x}_2 \end{bmatrix} = \begin{bmatrix} x_2 \\ u \end{bmatrix}
  $$

- Dynamics in matrix form:
  $$
  \dot{x} = \begin{bmatrix} \dot{x}_1 \\ \dot{x}_2 \end{bmatrix} = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix} x + \begin{bmatrix} 0 \\ 1 \end{bmatrix} u = \begin{bmatrix} x_2 \\ u \end{bmatrix}
  $$

> [!info]- Review: [[Matrix-vector multiplication]]
> Try to rewrite $\dot{x}$ by using $x$ and $u$, we will need to introduce a matrix 
![](https://i.imgur.com/a9zN6UU.png)
Remember that [[Matrix-vector multiplication]] is a [[linear combination]], and there for we can calculate it like this: 
![](https://i.imgur.com/tnXDf3D.png)
*Read more*: https://mbernste.github.io/posts/matrix_vector_mult/

- We can rename our output in general as $y_{output}$ (e.g., measured position):
  $$
  p = x_1 = \begin{bmatrix} 1 & 0 \end{bmatrix} x = y_{output}
  $$

*Summary*: 
![](https://i.imgur.com/StyImeQ.png)

- - -
##### A.2.2.1) State-Space Generalization

![](https://i.imgur.com/yS41Jz8.png)

**Matrices**:
1. **A**: System dynamics.
2. **B**: Input matrix.
3. **C**: Output matrix.

**General State-Space Equations**:
1. State Dynamics:
   $$
   \dot{x} = Ax + Bu
   $$
2. Output:
   $$
   y = Cx
   $$

- - -
### A.3) Example: 2D Point Mass (model with State-Space Equations)

**System Description**
- Position: $p_x$ and $p_y$.
- Inputs: Accelerations $u_x$ and $u_y$.

![](https://i.imgur.com/lVqPskQ.png)

**Extended State Variables**
1. $x_1 = p_x$ (position in $x$-direction).
2. $x_2 = \dot{p}_x$ (velocity in $x$-direction).
3. $x_3 = p_y$ (position in $y$-direction).
4. $x_4 = \dot{p}_y$ (velocity in $y$-direction).

2. $u_1 = u_x$ (controlled acceleration in $x$-direction).
3. $u_2 = u_y$ (controlled acceleration in $y$-direction).

2. $y_1 = p_x$ (position in $x$-direction - observed output). *//same as x_1*
3. $y_2 = p_y$ (position in $y$-direction - observed output). *//same as x_3*

**Write the matrices**: 
![](https://i.imgur.com/5EAYYhG.png)

#### A.3.1) State-Space Matrices

- State vector:
  $$
  x = \begin{bmatrix} x_1 \\ x_2 \\ x_3 \\ x_4 \end{bmatrix}
  $$
- Dynamics:
  $$
  \dot{x} = \begin{bmatrix} 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 0 & 0 \end{bmatrix} x + \begin{bmatrix} 0 & 0 \\ 1 & 0 \\ 0 & 0 \\ 0 & 1 \end{bmatrix} u
  $$
- Output:
  $$
  y = \begin{bmatrix} 1 & 0 & 0 & 0 \\ 0 & 0 & 1 & 0 \end{bmatrix} x
  $$

Again, these are our **[[General State-Space Equations]]**:
![](https://i.imgur.com/zJ72cAw.png)

### A.4) Conclusion: LTI Systems and Dimensions

[[Linear Time-Invariant (LTI) Systems]]: Foundation for analyzing robotic control systems.

![](https://i.imgur.com/fJw1bFm.png)

**General Dimensions**
1. **State Vector ($x$)**:
   - $x \in \mathbb{R}^n$.
2. **Input Vector ($U$)**:
   - $u \in \mathbb{R}^m$.
3. **Output Vector ($Y$)**:
   - $y \in \mathbb{R}^p$.

**Matrix Dimensions**
1. $A$: $n \times n$ (State dynamics).
2. $B$: $n \times m$ (Input mapping).
3. $C$: $p \times n$ (Output mapping).

**Dimensional Validations**
![](https://i.imgur.com/xRiQKWO.png)

> [!summary] **Conclusion**
> State-space representation:
>	- Compact and general.
>	- Allows for systematic analysis.
  >
>The A, B, and C matrices encapsulate system specifics.
>
> [[Linear Time-Invariant (LTI) Systems]]:
>	- Foundation for analyzing robotic control systems.
>
>Next lecture: Origins and derivations of these systems.

- - - 
## B) State-Space Models (Linear vs Non-Linear Systems) (🎦 video 3.2)

> [!todo]- State-Space Models
> Video: [https://youtu.be/W6AUOyj5bFA](https://youtu.be/W6AUOyj5bFA "Compartir vínculo")
><iframe width="560" height="315" src="https://www.youtube.com/embed/W6AUOyj5bFA?si=l_1n3zeGbm8GVuJd" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

### B.1) Recap: Linear Time-Invariant (LTI) Systems in State-Space Form

This lecture explores, the generality of the LTI model:
![](https://i.imgur.com/zJ72cAw.png)

Key components:
  - **State ($x$)**: Describes the current system behavior.
  - **Input ($u$)**: Controls or influences the system.
  - **Output ($y$)**: Observables or measurements of the system.

**System Matrices**:
  - $A$: Encodes the system's inherent *dynamic*s (e.g., physics).
  - $B$: Describes how *inputs* influence the system (e.g., actuators).
  - $C$: Describes how *outputs* are measured (e.g., sensors).

*Note*: the system dynamics $A$, are given to us, it is the nature of the system. But $B$ and $C$ are designed by us when selecting the actuators and sensors used. 

**Question**: How do we select the input $u$ to control the output $y$ of the system?
![](https://i.imgur.com/5b0JMnE.png)

- - -
### B.2) Revisiting the Car Model in State Space Form
#### B.2.1) Example1: Designing a Cruise Controller (velocity measurement)

*Remember* from [[Module 1 - Introduction to Controls and Dynamical Models]]

![](https://i.imgur.com/wY6DuVz.png)

**Dynamic Equation**:  $$
  \dot{v} = \frac{c}{m} u - \gamma v
  $$
  Where:
  - $v$: Velocity.
  - $u$: Control input.
  - $c$: Actuator constant.
  - $m$: Mass.
  - $\gamma$: Drag coefficient.

- **State-Space Representation**:
![](https://i.imgur.com/PWUgMPT.png)

*Summary*:
- State: $x = v$.
- Output: $y = Cx = v$.
- Matrices:
$$
A = -\gamma, \quad B = \frac{c}{m}, \quad C = 1
$$
- - - -
#### B.2.2) Example2: Designing a Self-Driving Car (position measurement)

**Same Dynamic Equation**:  $$
  \dot{v} = \frac{c}{m} u - \gamma v
  $$
  Where:
  - $v$: Velocity.
  - $u$: Control input.
  - $c$: Actuator constant.
  - $m$: Mass.
  - $\gamma$: Drag coefficient.

![](https://i.imgur.com/kkvGnmK.png)

*Summary*:
- **Expanded State**:
  $$
  x = \begin{bmatrix} p \\ v \end{bmatrix}
  $$
  - $p$: Position.
  - $v$: Velocity.

- **Dynamics**:
  $$
  \dot{x} = \begin{bmatrix} 0 & 1 \\ 0 & -\gamma \end{bmatrix} x + \begin{bmatrix} 0 \\ \frac{c}{m} \end{bmatrix} u
  $$
- **Output** (position):
  $$
  y = \begin{bmatrix} 1 & 0 \end{bmatrix} x
  $$

- - -
### B.3) Pendulum Example (non-linear models)

![](https://i.imgur.com/cHkq75O.png)

- **Nonlinear Dynamics**:
  $$
  \ddot{\theta} = -\frac{g}{L} \sin(\theta) + C U
  $$
  - $\theta$: Pendulum angle.
  - $L$: Length of the pendulum.
  - $g$: Acceleration due to gravity.
  - $C$: Torque constant.

#### B.3.1) Using Small Angle Approximation

For small $\theta$, $\sin(\theta) \approx \theta$.

![](https://i.imgur.com/AhqncQw.png)

 **State-Space Representation**:
![](https://i.imgur.com/7CPOKK7.png)

>**Note**: The actual state is the operating point ($x_o$) plus a small deviation ($\delta x$).
>$$ x = x_o + \delta x $$

*Summary*: 
  - State: 
    $$
    \delta x = \begin{bmatrix} \delta\theta \\ \delta\dot{\theta} \end{bmatrix}
    $$
  - Dynamics (around a small $\theta$):
    $$
    \delta\dot{x} = \begin{bmatrix} 0 & 1 \\ -\frac{g}{L} & 0 \end{bmatrix} \delta x + \begin{bmatrix} 0 \\ c \end{bmatrix} \delta u
    $$
  - Output ($\theta$ Pendulum angle):
    $$
    \delta y = \begin{bmatrix} 1 & 0 \end{bmatrix} \delta x
    $$

- - -
### B.4) Example: Two Robots on a Line (Swarm robotics)

![](https://i.imgur.com/HhoGyM8.png)

And we can control the velocities of these robots, 
![](https://i.imgur.com/G3oZyTU.png)

- **State Variables**:
  $$
  x = \begin{bmatrix} x_1 \\ x_2 \end{bmatrix}
  $$
  - $x_1$: Position of Robot 1.
  - $x_2$: Position of Robot 2.

- **Dynamics**:
  $$
  \dot{x} = \begin{bmatrix} 0 & 0 \\ 0 & 0 \end{bmatrix} x + \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} u = Iu
  $$

- **Output** (we measure the positions of each robot):
  $$
  y = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} x = Ix
  $$

#### B.4.1) The Rendezvous Problem

- **Objective**: Robots meet at the same position.

![](https://i.imgur.com/7ZECYFN.png)

- **Control Law**:
  $$
  u_1 = x_2 - x_1, \quad u_2 = x_1 - x_2
  $$
- **Closed-Loop Dynamics**:
  $$
  \dot{x} = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}\begin{bmatrix} x_2 - x_1 \\ x_1 - x_2 \end{bmatrix} = \begin{bmatrix} -x_1 + x_2 \\ x_1 - x_2 \end{bmatrix} = \begin{bmatrix} -1 & 1 \\ 1 & -1 \end{bmatrix} x
  $$
- **Outcome**: Robots move toward each other and meet.
 ![](https://i.imgur.com/LfkyVZh.png)

> [!info] Coming Soon
> *Note*: we will discuss this problem further when we introduce [[Stability of Linear Systems]] and the [[Consensus Equation]]. 
![](https://i.imgur.com/qsYAwyv.png)

- - -
### B.5) Unicycle Robot (non-linear system)

![](https://i.imgur.com/COdLfLB.png)

- **Non Linear Dynamics**:
  $$
  \begin{aligned}
  \dot{x} &= v \cos(\phi) \\
  \dot{y} &= v \sin(\phi) \\
  \dot{\phi} &= \omega
  \end{aligned}
  $$
#### B.5.1) Challenges - small angle is not a silver bullet

**Small Angle Approximation** (dumb idea, but let's try it)
- $\cos(\phi) \approx 1, \quad \sin(\phi) \approx \phi$.

![](https://i.imgur.com/hUX0ZU1.png)
- Nonlinear terms remain (e.g., $v \phi$).
- Simplification does not lead to a linear system.

- - -
### B.6) Key Takeaways: LTI and Non Linear Models

1. **LTI Models**:
   - General representation of dynamic systems.
   - Compactly encode system dynamics with $A$, $B$, $C$ matrices.
2. **Simplifications**:
   - Approximations (e.g., small angles) may not always yield valid LTI models.
3. **Next Steps**:
   - Develop systematic approaches for deriving LTI models from [[nonlinear systems]].

- - -
## C) Producing Linear Models from Nonlinear Systems (🎦 video  3.3)

> [!todo]- Linearizations
> Video: [https://youtu.be/Fg7Vb3haACk](https://youtu.be/Fg7Vb3haACk)
><iframe width="560" height="315" src="https://www.youtube.com/embed/Fg7Vb3haACk?si=C4Pv8cW6eglYMl33" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

### C.1) Introduction: Linearizations

 **Linearization**: The process of creating linear models from nonlinear systems.

**Analogy**: Classifying systems as "linear" and "nonlinear" is like classifying objects as "bananas" and "non-bananas":
![](https://i.imgur.com/REOvR6m.png)

- In other words, *most systems are nonlinear*, but many behave like linear systems around specific operating points.

**Goal**: 
* Generate linear models from nonlinear state-space models
* Create **local descriptions** of these nonlinear systems around operating points.

Let's see how to do this.

- - -
### C.2) Process of Linearization

**Goal**: 
* Generate linear models from nonlinear state-space models
* Create **local descriptions** of these nonlinear systems around operating points.

Here is a [[non-linear model]],
$$
  \dot{x} = f(x, u), \quad y = h(x)
  $$
where: 
* $f(x, u)$, is a non linear function
* $y = h(x)$ is also a non linear function

#### C.2.1) Find a "local description" around a operating point

1. **Define Operating Points**: Choose points where the system operates (e.g., pendulum straight down or up).

   - The actual state is the operating point ($x_o$) plus a small deviation ($\delta x$).
$$ x = x_o + \delta x $$
   - The control input is the nominal operating input point ($u_o$) plus a small deviation ($\delta u$). $$ u = u_o + \delta u $$
2. **Linearize the Model**: 
- The new equations of motion become: $$ \delta \dot{x} = \dot{x} - \dot{x_o} = \dot{x} - 0 = f(x_o + \delta x, u_o + \delta u)$$
- Taylor expand $f$ around $(x_o, u_o)$: 
![](https://i.imgur.com/jjnwUm6.png)

*Remember from*: [[Module 1 - Introduction to Controls and Dynamical Models]]
![](https://i.imgur.com/4sE1U8F.png)

> [!abstract]- #LearnMore about the [[Tayor Series]]
> Read More the [[Taylor Series]] [here](https://en.wikipedia.org/wiki/Taylor_series)
> ![](https://i.imgur.com/iljA5Hf.png)
> - - - 
> <iframe width="560" height="315" src="https://www.youtube.com/embed/3d6DsjIBzJ4" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
  
So, with the following assumptions, we can simplify, 
![](https://i.imgur.com/H9BYE61.png)

There, our Linear Approximation becomes, 
$$ \delta \dot{x} \approx A \delta x + B \delta u $$ 
- Where the [[Jacobians]] are,
$$A = \frac{\partial f}{\partial x}\Big|_{(x_o, u_o)}$$ $$B = \frac{\partial f}{\partial u}\Big|_{(x_o, u_o)}$$
- Similarly for output: 
 $$ \delta y \approx C \delta x $$
 - Where the [[Jacobian]] is,
  $$C = \frac{\partial h}{\partial x}\Big|_{x_o}$$ 
  3. **Result**: 
- Linearized system: $$ \delta \dot{x} = A \delta x + B \delta u, \quad \delta y = C \delta x $$

*Summary*: 
![](https://i.imgur.com/3IhQrnB.png)

> [!abstract]- #LearnMore about the [[Jacobian Matrix]]
> Video 1: https://youtu.be/VmfTXVG9S0U
> <iframe width="560" height="315" src="https://www.youtube.com/embed/VmfTXVG9S0U?si=9dHyF7YOILEH7zWn" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
> 
> - - - -
> 
> Video 2: https://youtu.be/Vnga_psnCAo?si=DWSUrf9ivYpAg3fh
> <iframe width="560" height="315" src="https://www.youtube.com/embed/Vnga_psnCAo?si=qzIHjhO5EJt-gWr5" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
 >
>- - - -
>
>**Video 3**: https://youtu.be/bohL918kXQk?si=RJuHcLEPoKrwD1mD
><iframe width="560" height="315" src="https://www.youtube.com/embed/bohL918kXQk?si=eUI0Jp2I0bCC0nyC" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
>
> - - - -
>
>Video 4: https://youtu.be/CGbBbH1e7Yw?si=ROU0GZ6tVrKbq4_o
><iframe width="560" height="315" src="https://www.youtube.com/embed/CGbBbH1e7Yw?si=KIyliMXLXv3g73OT" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
>
>- -  - -
>
>Extra: [https://youtu.be/p46QWyHQE6M](https://youtu.be/p46QWyHQE6M)
><iframe width="560" height="315" src="https://www.youtube.com/embed/p46QWyHQE6M?si=XlBD8XeIxFzyJjpk" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
>
>- - - -
>
>Video: [https://youtu.be/RCWkzzLgwf0](https://youtu.be/RCWkzzLgwf0 "Compartir vínculo")
><iframe width="560" height="315" src="https://www.youtube.com/embed/RCWkzzLgwf0?si=YLvD9CvRUJZHOEzT" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>


Now, we can compute the [[Jacobians]], 
![](https://i.imgur.com/vP9DR3a.png)

- - -
### C.3) Example 1: Inverted Pendulum
#### C.3.1) System Description (Inverted Pendulum)

![](https://i.imgur.com/LAVp559.png)

- Dynamics:  $$
  \ddot{\theta} = \frac{g}{L} \sin(\theta) + u \cos(\theta)
  $$
- State Variables:
  $$
  x = \begin{bmatrix} x_1 \\ x_2 \end{bmatrix} =\begin{bmatrix} \theta \\ \dot{\theta} \end{bmatrix}
  $$
- Output (the angle of the pendulum):
  $$
  y = \theta = x_1
  $$

Therefore, the [[non-linear system]], can be written like this, 
![](https://i.imgur.com/pAzn55M.png)

#### C.3.2) Linearization (Inverted Pendulum) - good model!

Pick an operating point, for example, when the pendulum is straight and balanced, 

- Operating Point: $\theta_{o} = 0$, $\dot{\theta}_{o} = 0$, $u_{o} = 0$.
![](https://i.imgur.com/s8IwRRn.png)

- Linearized Matrices ([[Jacobians]]):

Let's compute $A$, 

![](https://i.imgur.com/vlb8XwB.png)

Let's compute $B$, 

![](https://i.imgur.com/BpKDDmR.png)


Let's compute $C$, 

![](https://i.imgur.com/a3jCXyq.png)

After computing the [[Jacobians]], we get, 
  $$
  A = \begin{bmatrix} 0 & 1 \\ \frac{g}{L} & 0 \end{bmatrix}, \quad B = \begin{bmatrix} 0 \\ 1 \end{bmatrix}, \quad C = \begin{bmatrix} 1 & 0 \end{bmatrix}
  $$

Now we have a Linearized system around the Operating Point: $\theta_{o} = 0$, $\dot{\theta}_{o} = 0$, $u_{o} = 0$. 
$$ \delta \dot{x} = A \delta x + B \delta u, \quad \delta y = C \delta x $$
we can expand this model like this, 
$$
  \begin{bmatrix} \delta\dot{\theta} \\ \delta\ddot{\theta}  \end{bmatrix} = \begin{bmatrix} 0 & 1  \\ \frac{g}{L} & 0  \end{bmatrix}\begin{bmatrix} \delta\theta \\ \delta\dot{\theta} \end{bmatrix} + \begin{bmatrix} 0 \\ 1 \end{bmatrix}\delta{u}$$
finally,
$$
  \begin{bmatrix} \delta\dot{\theta} \\ \delta\ddot{\theta}  \end{bmatrix} = \begin{bmatrix} \delta\dot{\theta} \\ \frac{g}{L}\delta\theta + \delta{u}\end{bmatrix}$$

**Interpretation**:
1. **$\delta \dot{\theta}$**: is the angular velocity, (as expected from the state representation).

2. **$\delta \ddot{\theta} = \frac{g}{L} \delta \theta + \delta u$**, this is the linearized second-order equation of motion.
   - This term shows that:
     - The pendulum's angular acceleration ($\delta \ddot{\theta}$) depends on:
       - $\delta \theta$ (the angular displacement) scaled by $\frac{g}{L}$.
       - $\delta u$ (the input control).

- - -
### C.4) Example 2: Unicycle Robot (non-linear system)
#### C.4.1) System Description (Unicycle Robot)

![](https://i.imgur.com/TT9QTLP.png)

- Dynamics:
  $$
  \begin{aligned}
  \dot{x} &= v \cos(\theta) \\
  \dot{y} &= v \sin(\theta) \\
  \dot{\theta} &= \omega
  \end{aligned}
  $$
- State Variables:

![](https://i.imgur.com/Qzqud0Z.png)

In other words, 
  $$
  x = \begin{bmatrix} x \\ y \\ \phi \end{bmatrix}
  $$
- Inputs to the Robot: 
$$
  u = \begin{bmatrix} v \\ \omega \end{bmatrix}
  $$

- Output that we can measure (thanks to [[odometry]]):
$$
  y = x
  $$

#### C.4.2) Linearization (Unicycle Robot) - it still doesn't give us a good model 

- Operating Point:
	- straight at the origin, looking at the x direction: $x_{o} = 0$, $y_{o} = 0$, $\phi_{o} = 0$,
	- without moving: $v_{o} = 0$, $\omega_{o} = 0$.

- We then obtain the Linearized Matrices:
  $$
  A = \begin{bmatrix} 0 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{bmatrix}, \quad
  B = \begin{bmatrix} 1 & 0 \\ 0 & 0 \\ 0 & 1 \end{bmatrix}, \quad
  C = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}
  $$

And if we use this matrices for our Linearized system around the Operating Point, we get this, 
$$ \delta \dot{x} = A \delta x + B \delta u$$
$$
  \begin{bmatrix} \delta\dot{x} \\ \delta\dot{y} \\ \delta\dot{\phi} \end{bmatrix} = \begin{bmatrix} 0 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{bmatrix}\begin{bmatrix} \delta{x} \\ \delta{y} \\ \delta{\phi} \end{bmatrix} + \begin{bmatrix} 1 & 0 \\ 0 & 0 \\ 0 & 1 \end{bmatrix}\begin{bmatrix} \delta{v} \\ \delta{\omega} \end{bmatrix}$$
$$
  \begin{bmatrix} \delta\dot{x} \\ \delta\dot{y} \\ \delta\dot{\phi} \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \\ 0 \end{bmatrix} + \begin{bmatrix} \delta{v} \\ 0 \\ \delta{\omega} \end{bmatrix}$$
Which is really weird, since the small change in velocity in the y direction($\delta\dot{y}$), is $0$, it means that the Unicycle Robot now can use the throttle to move in the x axis, it can steer a little bit, but all that is not enough to move to the y direction. 

**Understanding the Result**:
1. **$\delta \dot{y} = 0$**:
   - This implies that small changes in the control inputs (linear velocity $\delta v$ or angular velocity $\delta \omega$) have no direct effect on $\delta y$.
   - **Why?**  
     The model is linearized at a point where the robot is not moving, and the heading angle $\phi = 0$. In this scenario:
     - Motion in the $y$-direction arises from the coupling between angular motion ($\omega$) and linear velocity ($v$).
     - Since $\phi = 0$, changes in $\omega$ do not result in $y$-direction motion during the linearized approximation.

2. **Physical Interpretation**:
   - At the operating point:
     - Small changes in the linear velocity $\delta v$ only affect motion along the $x$-axis.
     - Small changes in the angular velocity $\delta \omega$ result in changes in orientation $\delta \phi$, but without coupling to $\delta y$ in the linearized model.
   - This means that in this linearized framework, **the unicycle cannot directly move in the $y$-direction**.

3. **Limitations of the Linearization**:
   - The linearized model loses important nonlinear dynamics, such as how angular velocity $\omega$ over time contributes to motion in the $y$-direction via a curved trajectory.
   - **Reality**: If the robot rotates (nonlinear behavior), its orientation would change, leading to movement in the $y$-direction. However, this is not captured in the linearized dynamics around the rest state.

**Conclusion**:
This **linearized model** is valid at the specific operating point, but it does not mean that the robot is fundamentally incapable of moving in the $y$-direction.

> [!info] **Observations**
> - Linearization does not fully capture nonlinear dynamics.
>- Example Issue:
  >	- Linearized model suggests no control over $y$ direction at $\theta = 0$.
  >	- Nonlinear system can achieve motion in $y$ by turning and driving.

- - -
### C.5) Key Takeaways: Linearization Process

1. **Linearization Process**:
   - Approximate nonlinear systems around operating points.
   - Resulting models are simpler but only valid locally.
2. **Challenges**:
   - Linearization may fail to capture essential nonlinear behaviors (e.g., unicycle model).
3. **Practical Use**:
   - Linear models provide insights and simplify analysis.
   - Lessons from linear models often apply to nonlinear systems with modifications.

4. **Next Steps**:
   - Explore systematic methods for deriving useful linear models.

- - - -
## D) Behavior and Solutions of Homogeneous LTI Systems (doing the Math) (🎦 video 3.4)

> [!todo]- LTI Systems
> Video: [https://youtu.be/gzNy54XDur8](https://youtu.be/gzNy54XDur8)
><iframe width="560" height="315" src="https://www.youtube.com/embed/gzNy54XDur8?si=pFiXlISgsd0NnDTI" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

### D.1) Introduction: Studying LTI System Behavior

In this lecture, we focus on understanding **how [[LTI systems]] behave** by finding their *solutions* and examining their *dynamics*. 

The *solutions* we derive will allow us to talk about the system's behavior systematically.
![](https://i.imgur.com/KVPI47n.png)

**Starting Point: Simplifying the System**: We begin by simplifying the system, 

- Ignoring **input** and **output**, 

![](https://i.imgur.com/1iKvsmb.png)

* we focus purely on the system's inherent behavior, described by:
$$
  \dot{x} = A x
  $$
- Assume an initial condition $x(t_0)$ at some starting time $t_0$. 

This setup represents the *physical dynamics* of the system *without external interference*.
It is also known as a **[[homogeneous linear system]]**, as there is no external forcing term.

![|300](https://i.imgur.com/LqROi6E.png)

- - -
### D.2) Case 1: Using Scalars to Building Intuition

Let’s first analyze a scalar version of the [[homogeneous system]], where $x$ is a single number, not a vector:
$$
\dot{x} = a x
$$
**Note**: this is a **[[first-order linear differential equation]]**, and to solve it we can notice it is a [[separable differential equation]], so we apply that method to find a solution. 

> [!abstract]- #LearnMore about [[Ordinary Differential Equations (ODE)]]
> 
>
>**Characteristics of an ODE**:
>1. **Definition**: An ODE involves functions of a single independent variable (e.g., $t$) and its derivatives.
>
>
>2. **Order**: The order of an ODE is the highest derivative present in the equation.
>
>
>3. **Linear**: An ODE is linear if the dependent variable ($x$) and its derivatives appear only to the first power, and there are no products of $x$ and $\dot{x}$.
>
>
>**Example:** the equation, 
>$$
>\dot{x} = ax
>$$
>Is a **[[first-order linear ordinary differential equation]]**.
 > 	 - In this case, the independent variable is $t$, and $x$ is the dependent variable.
 > 	 - Here, $\dot{x}$ (or $\frac{dx}{dt}$) is the first derivative of $x$, so it is a **first-order ODE**.
  > 	 - This equation is **linear** because $x$ appears as $ax$, with no powers or products involving $\dot{x}$.
  > 	 - *Separable*: The equation can be solved by separating the variables $𝑥$ and $𝑡$  (dependent and independent variables).
  > 	 
  >- - - -
  >
  >Video: [https://youtu.be/ccRJtV6XWQE](https://youtu.be/ccRJtV6XWQE "Compartir vínculo")
  ><iframe width="560" height="315" src="https://www.youtube.com/embed/ccRJtV6XWQE?si=jpPO5TE-uolfxab4" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
  >
  >- - - --
  >
  >Video: [https://youtu.be/irtzsCr6k8M](https://youtu.be/irtzsCr6k8M)
  ><iframe width="560" height="315" src="https://www.youtube.com/embed/irtzsCr6k8M?si=-A9HW7yi1voFsA2r" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
  >
  >- - -- - 
  >
  >Other methods: [https://youtu.be/NLYpSMpSuMg](https://youtu.be/NLYpSMpSuMg)
  ><iframe width="560" height="315" src="https://www.youtube.com/embed/NLYpSMpSuMg?si=g2GnIpV2ZOkX-dfy" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
  
The solution to this equation is:
$$
x(t) = e^{a (t - t_0)} x_0
$$
where:
- $x_0$ is the initial condition at $t_0$.
- $e^{a (t - t_0)}$ is the scalar exponential.

> [!example]- How to get the solution
> For the differential equation,
>
> $$
> \dot{x} = ax
> $$
>
> We can see this is a **first-order linear separable ordinary differential equation**. The method used to solve it is the **separation of variables**. Here’s how it is solved step by step:
>
> **Step 1: Write the equation**
> Rewriting the equation in differential form:
> $$
> \frac{dx}{dt} = ax
> $$
>
> **Step 2: Separate the variables**
> Using the **separation of variables** method, rearrange the equation to isolate terms involving $x$ on one side and terms involving $t$ on the other:
> $$
> \frac{1}{x} dx = a \, dt
> $$
>
> **Step 3: Integrate both sides**
> Integrate both sides with respect to their respective variables:
> $$
> \int \frac{1}{x} dx = \int a \, dt
> $$
>
> The left-hand side gives:
> $$
> \ln |x|
> $$
>
> The right-hand side gives:
> $$
> at + C_1
> $$
>
> So:
> $$
> \ln |x| = at + C_1
> $$
>
> **Step 4: Solve for $x$**
> Exponentiate both sides to eliminate the natural logarithm:
> $$
> x = e^{at + C_1}
> $$
>
> Using the properties of exponents:
> $$
> x = e^{C_1} e^{at}
> $$
>
> Let $e^{C_1} = C$, where $C$ is an arbitrary constant:
> $$
> x = C e^{at}
> $$
>
> **Step 5: Apply the initial condition**
> If the initial condition $x(t_0) = x_0$ is provided, substitute $t = t_0$ and $x = x_0$ to find $C$:
> $$
> x_0 = C e^{a t_0}
> $$
>
> Solve for $C$:
> $$
> C = x_0 e^{-a t_0}
> $$
>
> Substitute $C$ back into the solution:
> $$
> x(t) = x_0 e^{a(t - t_0)}
> $$
>
> **Final Solution**
> $$
> x(t) = x_0 e^{a(t - t_0)}
> $$
>
> Where:
> - $x_0$ is the initial condition at $t_0$,
> - $e^{a(t - t_0)}$ represents the exponential growth (if $a > 0$) or decay (if $a < 0$).

#### D.2.1) Verifying the Solution of the ODE

To confirm this solution:
1. **Check the initial condition**:
   Substitute $t = t_0$:
   $$
   x(t_0) = e^{a (t_0 - t_0)} x_0 = x_0
   $$
   This satisfies the initial condition.
   ![](https://i.imgur.com/GRZycIR.png)

2. **Check the dynamics**:
   Compute the time derivative of $x(t)$:
   $$
   \frac{d}{dt} x(t) = a e^{a (t - t_0)} x_0
   $$
   > [!example]- Remember...
> ![](https://i.imgur.com/Lf6HrXe.png)
> Video: [https://youtu.be/m2MIpDrF7Es](https://youtu.be/m2MIpDrF7Es)
> <iframe width="560" height="315" src="https://www.youtube.com/embed/m2MIpDrF7Es?si=6zN3jL1HtCYEBee0" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

 Then, substituting back:
   $$
   \frac{d}{dt} x(t) = a x(t)
   $$
   This matches the original equation $\dot{x} = a x$.
   ![](https://i.imgur.com/nf0x13G.png)


Thus, the solution is valid. ✅

- - -
### D.3) Case 2: Solving the Matrix Case (Extending to Higher Dimensions)

For systems where $x \in \mathbb{R}^n$, the dynamics are:
$$
\dot{x} = A x
$$
The solution remains similar but uses a **[[matrix exponential]]**:
$$
x(t) = e^{A (t - t_0)} x_0
$$
Here, $e^{A (t - t_0)}$ is the **[[matrix exponential]]**, defined as a [[Taylor Series]]:
$$
e^{A t} = \sum_{k=0}^\infty \frac{A^k t^k}{k!}
$$
This extends the scalar exponential to matrices.
![](https://i.imgur.com/Wdz17zQ.png)

> [!abstract]- #LearnMore about [[Matrix Exponentials]]
> Video: [https://youtu.be/O85OWBJ2ayo](https://youtu.be/O85OWBJ2ayo)
> <iframe width="560" height="315" src="https://www.youtube.com/embed/O85OWBJ2ayo?si=5q35v_TPiSZ2fVBZ" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
> 
> - - - 
> 
>Video: [https://youtu.be/e_guF0dwwA4](https://youtu.be/e_guF0dwwA4)
><iframe width="560" height="315" src="https://www.youtube.com/embed/e_guF0dwwA4?si=UCaRGKrBUh-FKIlt" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

> [!abstract]- #LearnMore about [[Matrix Diagonalization]]
> > Video: [https://youtu.be/jO-Upx5dfmQ](https://youtu.be/jO-Upx5dfmQ "Compartir vínculo")
><iframe width="560" height="315" src="https://www.youtube.com/embed/jO-Upx5dfmQ?si=UCtamKrfaTWEMQW1" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
>
> - - - -- 
> 
> Video: [https://youtu.be/yJ3EfoJmTFg](https://youtu.be/yJ3EfoJmTFg)
> <iframe width="560" height="315" src="https://www.youtube.com/embed/yJ3EfoJmTFg?si=2CvnEJegYCfPXEou" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
> 

#### D.3.1) Why Matrix Exponentials Work

Definition of the exponential as a [[Taylor Series]] expansion:

- For a scalar exponential:
  $$
  e^{at} = \sum_{k=0}^\infty \frac{(at)^k}{k!}
  $$
- For a matrix $A$:
  $$
  e^{At} = \sum_{k=0}^\infty \frac{(A t)^k}{k!}
  $$

The [[matrix exponential]] allows us to generalize the behavior of exponentials to multidimensional systems. 

Especially, we care about the *derivative*, we can do **Term-by-Term Differentiation** to this **Infinite Series**,
![](https://i.imgur.com/GezWWs9.png)

*Note1*: take the derivative with respect to $t$,
![](https://i.imgur.com/R05y6De.png)
 (use the [[power rule]])
![](https://i.imgur.com/GAJCA2R.png)

*Note2*: We can *Re-indexing the summation* to adjust the index and simplify the series.
![](https://i.imgur.com/PrSrUkz.png)

Important observations:
- The **time derivative** of the [[matrix exponential]] behaves like a [[scalar exponential]]:
  $$
  \frac{d}{dt} e^{A t} = A e^{A t}
  $$
- **Identity at $t = t_0$**, it simplifies to the identity matrix:
   $$
   e^{A(t_0 - t_0)} = I
   $$

---
#### D.3.2) State Transition Matrix (fancy name for the Matrix Exponential)

The matrix exponential $e^{A (t - t_0)}$ is also called the **[[State Transition Matrix]]** and is often denoted:
$$
\Phi(t, t_0) = e^{A (t - t_0)}
$$
So we can rewrite our differential equation, using this new definition, 
![](https://i.imgur.com/pdAGTs3.png)

We can use $t_0$, 
$$
x(t) = \Phi(t, t_0) x(t_0)
$$
or in general, use $\tau$, 
$$
x(t) = \Phi(t, \tau) x(\tau)
$$
Just as before, the properties of the [[matrix exponential]] still apply, 
![](https://i.imgur.com/Ikcnhfl.png)

- - -
### D.4) Including Inputs: Find the General Solution for a Controlled System

For systems with inputs:
$$
\dot{x} = A x + B u
$$
The solution incorporates the input's influence:
$$
x(t) = \Phi(t, t_0) x(t_0) + \int_{t_0}^t \Phi(t, \tau) B u(\tau) \, d\tau
$$
**Key Terms**:
- $\Phi(t, t_0)$: The [[state transition matrix]].
- $\int_{t_0}^t \Phi(t, \tau) B u(\tau) \, d\tau$: The effect of the input $u(\tau)$ on the state over time. Also known as a [[Convolution Integral]]. 

> [!abstract]- #LearnMore about the [[Convolution]]
> ![](https://i.imgur.com/ooRLBrh.png)
> Read more [here](https://tutorial.math.lamar.edu/classes/de/convolutionintegrals.aspx)
>
> Video: [https://youtu.be/IOXzLMqcLbg](https://youtu.be/IOXzLMqcLbg)
> <iframe width="560" height="315" src="https://www.youtube.com/embed/IOXzLMqcLbg?si=msCHEr6QN7LSxjzj" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
> 
> - - - 
> 
> Video: [https://youtu.be/acAw5WGtzuk](https://youtu.be/acAw5WGtzuk)
> <iframe width="560" height="315" src="https://www.youtube.com/embed/acAw5WGtzuk?si=g1Onp6D_qwYAGg0s" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

#### D.4.1) Validation of General Solution

1. **Check Initial Condition**:
   At $t = t_0$, the integral term vanishes:
   $$
   x(t_0) = \Phi(t_0, t_0) x(t_0) = x(t_0)
   $$
   This satisfies the initial condition.
    ![](https://i.imgur.com/GRZycIR.png)

2. **Check Dynamics**:
   Differentiating $x(t)$:
   - The first term contributes $A x$.
	![](https://i.imgur.com/ZPATKCR.png)
   - The second term,
	   ![](https://i.imgur.com/jEmVivf.png)
	requires us to use the **[[Leibniz's Integral rule]]** for differentiation under the integral sign:
     $$
     \frac{d}{dt} \int_{t_0}^t \Phi(t, \tau) B u(\tau) \, d\tau = \Phi(t, t) B u(t) + \int_{t_0}^t \frac{d}{dt} \Phi(t, \tau) B u(\tau) \, d\tau
     $$
   After simplification, 
   ![](https://i.imgur.com/WjFZVKs.png)

   this matches the equation $\dot{x} = A x + B u$.
    ![](https://i.imgur.com/nf0x13G.png)

Thus, the solution is valid. ✅

> [!abstract]- #LearnMore about [[Leibniz Integral Rule]]
> Video: [https://youtu.be/zbWihK9ibhc](https://youtu.be/zbWihK9ibhc)
> <iframe width="560" height="315" src="https://www.youtube.com/embed/zbWihK9ibhc?si=ZHWR6_aR6sGl2yJF" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
> 
> - - - 
> 
> Video: [https://youtu.be/9yjE1_0mc2Y](https://youtu.be/9yjE1_0mc2Y)
> <iframe width="560" height="315" src="https://www.youtube.com/embed/9yjE1_0mc2Y?si=Y24u51AJASYzPZdP" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
> 

- - -
#### D.5) Using the General Solution for the Output Equation

**General LTI System**:
1. State dynamics:
   $$
   \dot{x} = Ax + Bu
   $$
	with General Solution, 
	$$
x(t) = \Phi(t, t_0) x(t_0) + \int_{t_0}^t \Phi(t, \tau) B u(\tau) \, d\tau
$$


2. For systems with measured outputs:
   $$
   y = Cx
   $$

	The output is derived directly from the state solution.
![](https://i.imgur.com/bdKalmT.png)

- - -
### D.5) Summary: the State Equation Solution 

After all the mathematical groundwork, the behavior of LTI systems can be expressed as the **State Equation**:
$$
x(t) = \Phi(t, t_0) x(t_0) + \int_{t_0}^t \Phi(t, \tau) B u(\tau) \, d\tau
$$
where $\Phi(t, t_0) = e^{A (t - t_0)}$.

- The **state transition matrix** $\Phi(t, t_0)$ is critical for solving LTI systems:
  $$
  \Phi(t, t_0) = e^{A(t - t_0)}
  $$


- **Output Equation**, is derived directly from the state:
  $$
  y(t) = Cx(t)
  $$
- These solutions are foundational for analyzing system behavior.
- This formalism allows us to describe the behavior of LTI systems comprehensively and prepares us to analyze **stability** and performance in subsequent lectures.

- - - 
## E) Stability in LTI Systems(🎦 video 3.5)

> [!todo]- Stability
> Video: [https://youtu.be/dvtaU00z2Wc](https://youtu.be/dvtaU00z2Wc "Compartir vínculo")
><iframe width="560" height="315" src="https://www.youtube.com/embed/dvtaU00z2Wc?si=eUeVxZHB79aE-X6v" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

### E.1) Introduction to Stability

- In the previous lecture, we worked through the technical details to derive the *general solution of an LTI system*.

$$
x(t) = \Phi(t, t_0) x(t_0) + \int_{t_0}^t \Phi(t, \tau) B u(\tau) \, d\tau
$$

- The reason wasn't just to enjoy mathematical rigor but to use that understanding to analyze **[[stability]]**.

- [[Stability]] is crucial because if a system **blows up**, there's nothing we can do:
  - Quadcopters fall out of the sky.
  - Robots drive off into the void.
  - Cars crash into obstacles.

![](https://i.imgur.com/mku9YmD.png)

*Remember* from [[Module 1 - Introduction to Controls and Dynamical Models]]
![](https://i.imgur.com/38MDQgE.png)

- **Design objectives are layered**:
  1. **First priority**: Ensure **stability**.
  2. Once stable, work on tracking references, 
  3. then robustness, and efficiency.
  4. Finally, optimize for speed, energy usage, etc.

- - -
### E.2) Starting Simple: Scalar Systems with No Input (checking stability)

 Consider the scalar system:
$$
\dot{x} = ax
$$

Solution:
$$
x(t) = e^{at} x(0)
$$

**What Happens for Different $a$?**
1. **If $a > 0$:**
   - $e^{at}$ grows exponentially.
   - The system **blows up**.
![](https://i.imgur.com/BlrgIeV.png)

2. **If $a < 0$:**
   - $e^{at}$ decays exponentially.
   - The system **goes to zero** ($x(t) \to 0$).
![](https://i.imgur.com/xTKvgnZ.png)

3. **If $a = 0$:**
   - $e^{at} = 1$.
   - The system does **nothing**: $x(t) = x(0)$.

![](https://i.imgur.com/2mZOWzJ.png)

Notice we only have 3 possible outcomes, 
![](https://i.imgur.com/zrwWxBH.png)

![](https://i.imgur.com/ZjHyhB8.png)

- - -
### E.3) Three Types of Stability

1. **[[Asymptotic Stability]]**:
   - The system is asymptotically stable for all initial conditions, if:
     $$
     x(t) \to 0 \quad \forall x(0)
     $$
![](https://i.imgur.com/KB6Q5jB.png)

2. **[[Instability]]**:
   - The system is unstable if the initial condition that blows up the system exist:
     $$
     \exists x(0) \, \text{s.t. } x(t) \to \infty
     $$
![](https://i.imgur.com/vG2O6Bb.png)

3. **[[Critical Stability]]**:
   - The system is critically stable if:
     - $x(t)$ neither blows up nor converges to zero
![](https://i.imgur.com/R9ruY8p.png)

- - -
### E.4) Generalizing to Matrices: how do we determine stability? 

Systems of the Form (with no controller input)
$$
\dot{x} = Ax
$$
remember, these system have the solution, 
$$
x(t) = e^{A (t - t_0)} x_0
$$

- Here, $x$ is a vector, and $A$ is a matrix.
- For matrices, we can’t just say $A > 0$ or $A < 0$ because those terms don’t apply to matrices.
- Instead, we use **[[eigenvalues]]**! but why?!

#### E.4.1) Recap: What are Eigenvalues? 

For those of you who don't know/or do not remember what [[eigenvalues]] are.

**What Are Eigenvalues?**
- [[Eigenvalues]] ($\lambda$) are **special numbers** associated with matrices that help describe how matrices transform vectors.
- If you have a matrix $A$ and a vector $v$, and their product can be expressed as:
  $$
  A v = \lambda v
  $$
  - This means that applying $A$ to $v$ **scales** the vector $v$ by the factor $\lambda$ (the eigenvalue).
  - The vector $v$ is called an **[[eigenvector]]**, and $\lambda$ is the corresponding [[eigenvalue]].
   ![](https://i.imgur.com/CmlG6Fg.png)

> [!abstract]- #LearnMore about [[Eigenvectors]] and [[Eigenvalues]]
> Video: [https://youtu.be/PFDu9oVAE-g](https://youtu.be/PFDu9oVAE-g)
> <iframe width="560" height="315" src="https://www.youtube.com/embed/PFDu9oVAE-g?si=Rw04tO-hsLXFLxmA" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
> 
> - - -- 
> 
> Video: [https://youtu.be/QYS-ML_vn4k](https://youtu.be/QYS-ML_vn4k)
> <iframe width="560" height="315" src="https://www.youtube.com/embed/QYS-ML_vn4k?si=uBCMIjEoDt8J64Eo" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
> 
> -  - - -
> 
> Video: [https://youtu.be/Zwb5eiYcL8w](https://youtu.be/Zwb5eiYcL8w)
> <iframe width="560" height="315" src="https://www.youtube.com/embed/Zwb5eiYcL8w?si=HxybHc57i1d3Jeow" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
> 
> - - - 
> 
> Video: [https://youtu.be/XXjoh8L1HkE](https://youtu.be/XXjoh8L1HkE)
> <iframe width="560" height="315" src="https://www.youtube.com/embed/XXjoh8L1HkE?si=9IdwWygt3b2xzDk1" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
> 
> - - - 
> 
> *Examples*: 
> * [Sources and Sinks](https://youtu.be/NaNdkCPLftc?si=XpbLPB6XEj90N3q3)
> * [Saddle Points and Instability](https://youtu.be/fA86UJcFM60?si=rSK1QAowR5uxVw90)
> * [Complex Eigenvalues](https://youtu.be/b7389fIVey0?si=2ligVJn3Lk63Hh_X)
>  
> - - - 

> [!todo]- Remember...
>  Matrix Exponentials: [https://youtu.be/O85OWBJ2ayo](https://youtu.be/O85OWBJ2ayo)
> ![](https://i.imgur.com/VT6OU3a.png)
> ![](https://i.imgur.com/VOe4HMW.png)
> - - - 
> 
> Diagonalization: [https://youtu.be/yJ3EfoJmTFg](https://youtu.be/yJ3EfoJmTFg)
> <iframe width="560" height="315" src="https://www.youtube.com/embed/yJ3EfoJmTFg?si=2CvnEJegYCfPXEou" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
>
>- - -  -
> 
> Diagonalization: [https://youtu.be/jO-Upx5dfmQ](https://youtu.be/jO-Upx5dfmQ "Compartir vínculo")
><iframe width="560" height="315" src="https://www.youtube.com/embed/jO-Upx5dfmQ?si=UCtamKrfaTWEMQW1" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

**Key Points About Eigenvalues**:
1. **Nature**:
   - [[Eigenvalues]] can be **complex numbers** (not limited to real numbers).
   ![](https://i.imgur.com/OhSIxyU.png)
   - They generalize the concept of scaling factors for transformations in higher dimensions.

2. **Intuition**:
   - [[Eigenvalues]] describe how the matrix $A$ acts in the directions of its [[eigenvectors]].
   - Along the [[eigenvector]] direction, the matrix scales the vector by $\lambda$.
   - You can think of [[eigenvectors]] as "directions" and [[eigenvalues]] as "magnitudes" in those directions.

**Why Are Eigenvalues Important?**
- They are **fundamental tools** for understanding matrix behavior in systems.
- In many cases, matrix systems can be thought of as a combination of **scalar systems** in the directions of eigenvectors.

**How to Compute Eigenvalues?**
- If you’re using computational tools, finding eigenvalues is straightforward:
  - **MATLAB**: Use the `eig(A)` command to compute the eigenvalues of a matrix $A$.
  ![](https://i.imgur.com/i7VZn7E.png)
  - **Python** (NumPy): Use `np.linalg.eig(A)`.
  - Most programming languages or libraries for linear algebra have similar commands.
  - You can also get the [[eigenvalues]] by solving the [[characteristic equation]]
	![](https://i.imgur.com/KkUkPqF.png)

- - - -
#### E.4.2) Example: Matrix Systems (Saddle Points and Instability)

For the system:
$$
\dot{x} = A x
$$

we know the solution is:
$$
x(t) = \Phi(t, t_0) x_0
$$

where:
$$
\Phi(t, t_0) = e^{A(t-t_0)}
$$

We also know that the matrix exponential is given by the infinite series:

$$
\Phi(t, t_0) = e^{A(t-t_0)} = \sum_{k=0}^\infty \frac{(A(t - t_0))^k}{k!} = I + A(t-t_0) + \frac{A^2 (t-t_0)^2}{2!} + \frac{A^3 (t-t_0)^3}{3!} + \dots
$$

Now...
Computing $\Phi(t, t_0)$ is computationally heavy for most $A$ matrices.

But...
There is one category of $A$ matrices that simplifies the computations.
These are the [[diagonal matrices]].

**Properties of Diagonal Matrices**:
There are some interesting properties of diagonal matrices.

First, recall the definition of the [[eigenvectors]] and [[eigenvalues]] of a matrix:

$$
A v = \lambda v,
$$

which can be rewritten as:
$$
(A - \lambda I) v = 0,
$$

where the [[eigenvalues]] are calculated using:

$$
\det(A - \lambda I) = 0.
$$

It turns out that for [[diagonal matrices]], we can always find the [[eigenvalues]] in their columns with their corresponding [[eigenvectors]].

For example, consider the following [[diagonal matrix]] $A$:

$$
A =
\begin{pmatrix}
\lambda_1 & 0 \\
0 & \lambda_2
\end{pmatrix}
$$

where $\lambda_1$ and $\lambda_2$ are the eigenvalues, and:

$$
v_1 =
\begin{pmatrix}
1 \\
0
\end{pmatrix}
$$

is the eigenvector associated with $\lambda_1$, and:

$$
v_2 =
\begin{pmatrix}
0 \\
1
\end{pmatrix}
$$

is the eigenvector associated with $\lambda_2$.

 **How does this property help us?**
Well, consider the same [[diagonal matrix]] $A$,
$$
A =
\begin{pmatrix}
\lambda_1 & 0 \\
0 & \lambda_2
\end{pmatrix}
$$
As part of our model, 
$$
\dot{x} = A x
$$

The computations simplify to the form:

$$
\Phi(t, t_0) =
\begin{pmatrix}
1 + \lambda_1(t - t_0) + \frac{\lambda_1^2(t - t_0)^2}{2!} + \frac{\lambda_1^3(t - t_0)^3}{3!} + \dots & 0 \\
0 & 1 + \lambda_2(t - t_0) + \frac{\lambda_2^2(t - t_0)^2}{2!} + \frac{\lambda_2^3(t - t_0)^3}{3!} + \dots
\end{pmatrix}
$$

We can notice that these polynomials are special since they fit the definition:

$$
e^{\lambda t} = 1 + \lambda t + \frac{\lambda^2 t^2}{2!} + \frac{\lambda^3 t^3}{3!} + \dots.
$$

Therefore, we can simplify even further and say:

$$
\Phi(t, t_0) =
\begin{pmatrix}
e^{\lambda_1(t - t_0)} & 0 \\
0 & e^{\lambda_2(t - t_0)}
\end{pmatrix}
$$

**Note**: This analytical solution will save us time from computing the infinite series.

**Visualize this solution**:

$$
x(t) = \Phi(t, t_0) x_0
$$
which simplifies to, 
$$
x(t) = \begin{pmatrix}
e^{\lambda_1(t - t_0)} & 0 \\
0 & e^{\lambda_2(t - t_0)}
\end{pmatrix} x_0
$$
this creates the **Saddle Point** in the [[Phase portrait]], 
![](https://i.imgur.com/OgVH15b.png)
*Source* [here](https://youtu.be/fA86UJcFM60?si=KqYPhkHfvnMNGzPl)

This solution gives us the following intuition:
1. The eigenvalues of the diagonal matrix $A$ ( $\lambda_1$ and $\lambda_2$ ) directly control the behavior of the system, as seen in the exponential terms $e^{\lambda_1(t-t_0)}$ and $e^{\lambda_2(t-t_0)}$.
2. Diagonal matrices simplify matrix exponentials because there is no need for off-diagonal computations, reducing computational overhead significantly.
![](https://i.imgur.com/hy9ymLt.png)

> [!example]- *But what can we do if $A$ is not a diagonal matrix?*
> 
> **The Importance of Diagonal Matrices**
> 
> Since we now see the beauty and importance of the diagonal matrix and how it helps us compute the solution efficiently, we should aim to make all our systems resemble a diagonal matrix.
> 
> ---
> 
> **A nice trick: Change of Basis**
> 
> To transform a matrix, we can use the following trick:
> 
> Let’s say there exists an invertible matrix $P$ such that:
> 
> $$
> A_{\text{ugly}} = P D P^{-1},
> $$
> 
> where:
> 
> - $A_{\text{ugly}}$: The original "ugly" matrix.
> - $P$: The matrix with the change of basis (constructed from the eigenvectors of $A_{\text{ugly}}$).
> - $D$: A "pretty" diagonal matrix containing the eigenvalues of $A_{\text{ugly}}$.
> 
> **How it works** - *Steps*:
> 	1. **Change of Basis:** Use $P$ to transform $A_{\text{ugly}}$ into a diagonal matrix $D$. The matrix $P$ aligns the column vectors with the eigenvectors of $A_{\text{ugly}}$.
> 	2. **Scaling:** Scale the column vectors of $P$ by the corresponding eigenvalues (these form the diagonal entries of $D$).
> 	3. **Return to Original Basis:** Transform back to the original basis using $P^{-1}$.
> *Watch a visualization [here](https://youtu.be/yJ3EfoJmTFg?si=BF7zYoo2IoctvPMz)*
> 
> ---
> 
> **Extending the Trick to Power Matrices**
> 
> What is nice about this trick is that it extends to power matrices.
> 
> If:
> 
> $$
> A = P D P^{-1},
> $$
> 
> then:
> 
> $$
> A^2 = (P D P^{-1})(P D P^{-1}),
> $$
> 
> which simplifies to:
> 
> $$
> A^2 = P D^2 P^{-1}.
> $$
> 
> By induction, we can generalize:
> 
> $$
> A^n = P D^n P^{-1}.
> $$
> 
> This highlights the computational advantage of diagonalization, as $D^n$ (a diagonal matrix raised to a power) is trivial to compute compared to $A^n$.
> 
> ---
> 
> **Simplifying $e^{At}$ Using Diagonalization**
> 
> The nice thing is that now we can rewrite $e^{At}$. From the definition of the matrix exponential:
> 
> $$
> e^{At} = \sum_{k=0}^\infty \frac{(At)^k}{k!}.
> $$
> 
> Substituting $A = P D P^{-1}$, we get:
> 
> $$
> e^{At} = \sum_{k=0}^\infty \frac{(P D P^{-1} t)^k}{k!} = \sum_{k=0}^\infty \frac{P(D  t)^k P^{-1}}{k!}
> $$
> 
> By matrix multiplication properties (associativity and commutativity), this simplifies to:
> 
> $$
> e^{At} = P \left( \sum_{k=0}^\infty \frac{(D t)^k}{k!} \right) P^{-1}.
> $$
> 
> Recognizing the term in parentheses as $e^{Dt}$, we have:
> 
> $$
> e^{At} = P e^{Dt} P^{-1}.
> $$
> 
> **General Case for $e^{Dt}$:**
> If $D$ is a diagonal matrix, its exponential is straightforward:
> $$
> e^{Dt} =
> \begin{pmatrix}
> e^{\lambda_1 t} & 0 & \cdots & 0 \\
> 0 & e^{\lambda_2 t} & \cdots & 0 \\
> \vdots & \vdots & \ddots & \vdots \\
> 0 & 0 & \cdots & e^{\lambda_n t}
> \end{pmatrix}.
> $$
> 
> Thus, the final result is:
> $$
> e^{At} = P
> \begin{pmatrix}
> e^{\lambda_1 t} & 0 & \cdots & 0 \\
> 0 & e^{\lambda_2 t} & \cdots & 0 \\
> \vdots & \vdots & \ddots & \vdots \\
> 0 & 0 & \cdots & e^{\lambda_n t}
> \end{pmatrix}
> P^{-1}.
> $$
> 
> ---
> 
> **General Solution for the System**
> 
> For the system:
> 
> $$
> \dot{x} = A x,
> $$
> 
> the solution is:
> 
> $$
> x(t) = \Phi(t, t_0) x_0,
> $$
> 
> where:
> 
> $$
> \Phi(t, t_0) = e^{A(t-t_0)}.
> $$
> 
> If $A$ is diagonalizable, then:
> 
> $$
> \Phi(t, t_0) = P e^{D(t-t_0)} P^{-1},
> $$
> 
> where:
> $$
> D =
> \begin{pmatrix}
> \lambda_1 & 0 & \cdots & 0 \\
> 0 & \lambda_2 & \cdots & 0 \\
> \vdots & \vdots & \ddots & \vdots \\
> 0 & 0 & \cdots & \lambda_n
> \end{pmatrix},
> $$
> and:
> $$
> P = \begin{pmatrix} v_1 & v_2 & \cdots & v_n \end{pmatrix},
> $$
> where each column $v_i$ is the eigenvector corresponding to eigenvalue $\lambda_i$.
> 
> ---
> 
> **Key Insights**:
> 1. **Simplification via Diagonalization:** Diagonalization reduces computational complexity, making operations like powers and exponentials of matrices easier.
> 2. **Efficient Computation:** Computing $e^{At}$ for diagonalizable $A$ is straightforward, leveraging the exponential of a diagonal matrix.
> 3. **System Dynamics:** The eigenvalues of $A$ directly control the behavior of the system, such as growth, decay, or oscillations, as reflected in terms like $e^{\lambda_i t}$.

> [!abstract]- #LearnMore about [[Matrix Diagonalization]]
> Video: [https://youtu.be/jO-Upx5dfmQ](https://youtu.be/jO-Upx5dfmQ "Compartir vínculo")
><iframe width="560" height="315" src="https://www.youtube.com/embed/jO-Upx5dfmQ?si=UCtamKrfaTWEMQW1" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
>
> - - - -- 
> 
> Video: [https://youtu.be/yJ3EfoJmTFg](https://youtu.be/yJ3EfoJmTFg)
> <iframe width="560" height="315" src="https://www.youtube.com/embed/yJ3EfoJmTFg?si=2CvnEJegYCfPXEou" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
> 
> - - - 
> 
> Video: [https://youtu.be/EJG6gBeVdfw](https://youtu.be/EJG6gBeVdfw)
> <iframe width="560" height="315" src="https://www.youtube.com/embed/EJG6gBeVdfw?si=2d1rDVqdeSpPIGB-" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
> 

#### E.4.3) Example: Matrix Systems (Imaginary Eigenvalues and Center Fixed Points)

*Pendulum*
![](https://i.imgur.com/mElkDbP.png)
![](https://i.imgur.com/gm7XZw1.png)
Source [here](https://youtu.be/b7389fIVey0?si=J0UMhYPVqk2ZrEB4)

*Inverted Pendulum*: unstable
![](https://i.imgur.com/W2Jjs42.png)

#### E.4.4) Stability Conditions in Matrix Systems (using Eigenvalues)

For the system,
![](https://i.imgur.com/pAUynIR.png)

**Conditions**:
1. **Asymptotic Stability**:
   - The system is asymptotically stable if and only if:
     $$
     \text{Re}(\lambda) < 0 \quad \forall \lambda \in \text{eig}(A)
     $$
![](https://i.imgur.com/kC5VHR1.png)


2. **Instability**:
   - The system is unstable if:
     $$
     \exists \lambda\in \text{eig}(A) \, \text{s.t. } \text{Re}(\lambda) > 0
     $$
![](https://i.imgur.com/ht5FKRy.png)

3. **Critical Stability**:
   - The system is critically stable if:
     - $\text{Re}(\lambda) \leq 0 \, \forall \lambda \in \text{eig}(A)$, (at least one eigenvalue has $\text{Re}(\lambda) = 0$).
     - OR
     - two purely imaginary eigenvalues and the rest have negative real part.
![](https://i.imgur.com/zZmGhVW.png)

- - -
### E.5) Key Takeaways: Stability of Linear Systems

1. Stability depends on the eigenvalues of $A$:
   - **Asymptotically Stable**: $\text{Re}(\lambda) < 0 \quad \forall \lambda$.
   - **Unstable**: $\exists \lambda \, \text{s.t. } \text{Re}(\lambda) > 0$.
   - **Critically Stable**: Eigenvalues have $\text{Re}(\lambda) \leq 0$, with at least one on the imaginary axis.

![](https://i.imgur.com/qWJoLRN.png)

![](https://i.imgur.com/ZjP9yti.png)

> [!abstract]- #LearnMore about [[Stability of Linear Systems]]
> Video: [https://youtu.be/XXjoh8L1HkE](https://youtu.be/XXjoh8L1HkE)
> <iframe width="560" height="315" src="https://www.youtube.com/embed/XXjoh8L1HkE?si=9IdwWygt3b2xzDk1" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
> 
> - - - 
> 
> *Examples*: 
> * [Sources and Sinks](https://youtu.be/NaNdkCPLftc?si=XpbLPB6XEj90N3q3)
> * [Saddle Points and Instability](https://youtu.be/fA86UJcFM60?si=rSK1QAowR5uxVw90)
> * [Complex Eigenvalues](https://youtu.be/b7389fIVey0?si=2ligVJn3Lk63Hh_X)
> 
> - - - -
>  
>  Video: [https://youtu.be/9Nj0AVQ56cs](https://youtu.be/9Nj0AVQ56cs)
>  <iframe width="560" height="315" src="https://www.youtube.com/embed/9Nj0AVQ56cs?si=Pj1xqMd7G2ftcMfN" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
>
>- - - -
>
>Video: 
><iframe width="560" height="315" src="https://www.youtube.com/embed/dpbRUQ-5YWc?si=JW9IJBwnIxICxvSC" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
>
> - - - -
>  
> Video: [https://youtu.be/p9qrHdPEe28](https://youtu.be/p9qrHdPEe28)
>  <iframe width="560" height="315" src="https://www.youtube.com/embed/p9qrHdPEe28?si=xG_yncu45eyKFF2M" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

2. Eigenvalues give insight into system behavior:
   - Negative real parts: Stable behavior.
   - Positive real parts: Unstable behavior.
   - Zero or purely imaginary eigenvalues: Critical stability.

3. **Design Goal**: Ensure the closed-loop system has eigenvalues with negative real parts to guarantee stability.

![](https://i.imgur.com/Yv4TLgG.png)

- - -
## F) Swarm Robotics Control: The Consensus Equation (🎦 video 3.6)

> [!todo]- Swarm Robotics
> Video: [https://youtu.be/nTclZAoQ7c0](https://youtu.be/nTclZAoQ7c0)
><iframe width="560" height="315" src="https://www.youtube.com/embed/nTclZAoQ7c0?si=L-K93Uf51OhzUjRR" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

### F.1) Recap: Stability and Eigenvalues 

From the previous lecture, we learned that [[eigenvalues]] play a fundamental role in understanding the [[stability]] properties of linear systems. 

Specifically:
- If all eigenvalues have **strictly negative real parts**, the system is **asymptotically stable**.
- If any eigenvalue has a **positive real part**, the system **becomes unstable**.
- If eigenvalues are **purely imaginary** or **zero**, the system may exhibit **critical stability**.

![](https://i.imgur.com/qWJoLRN.png)

![](https://i.imgur.com/ZjP9yti.png)

The focus today is to use these ideas to address a fundamental problem in swarm robotics: 
**The Rendezvous Problem**.

![](https://i.imgur.com/LfkyVZh.png)
More info [here](https://youtu.be/xntgijGja2s?si=vuUC3yvKJHbXNdpK)

- - - 
### F.2) The Rendezvous Problem in Swarm Robotics

![](https://i.imgur.com/8hFSN6p.png)

**Problem Statement**:
In swarm robotics, we have a collection of mobile robots that:
1. **Measure relative displacement of their neighbors** (e.g., $x_i - x_j$).
2. **Lack global positioning information**, meaning they do not know their absolute positions.

**Goal**:
Achieve **rendezvous**: make all robots meet at the same position **without pre-specifying the meeting point**.

**Challenge**:
Robots do not know their global location (e.g., "the origin"). Instead, they must rely on **local relative measurements** of their neighbors.
![](https://i.imgur.com/pFXfgYc.png)

- - -
#### F.2.1) The Two-Robot Case (check for stability)

For two robots ($x_1, x_2$):

![](https://i.imgur.com/QAbWSYB.png)

1. Define control laws (the agents simply aim towards each other):
$$
   u_1 = x_2 - x_1, \quad u_2 = x_1 - x_2
   $$

2. Write the system dynamics:
   $$
   \dot{x} = A x, \quad A = \begin{pmatrix} -1 & 1 \\ 1 & -1 \end{pmatrix}.
   $$

3. Eigenvalues of $A$:
   - Using MATLAB (or similar), we find:$$
     \lambda_1 = 0, \quad \lambda_2 = -2.
     $$
   - Interpretation:
     - One eigenvalue is **0**.
     - The other eigenvalue is **negative**.

![](https://i.imgur.com/2mOS2dZ.png)

4. Stability Analysis:
   - A zero eigenvalue suggests **[[critical stability]]**.

- - -
##### F.2.1.1) Null Space of "A" (the rendezvous meeting point)

*Did you know?*: The **critically stable** system does not converge to the origin but instead to the **null space** of $A$.
![](https://i.imgur.com/thBlfUC.png)

> [!abstract]- #LearnMore about the [[Null Space]]
> Video: [https://youtu.be/uQhTuRlWMxw](https://youtu.be/uQhTuRlWMxw)
> <iframe width="560" height="315" src="https://www.youtube.com/embed/uQhTuRlWMxw?si=g4eM9O2lOWm2o9BM" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

Let's recap....
The **null space** of $A$ is defined as:
$$
\text{Null}(A) = \{ x \mid A x = 0 \}.
$$
It means, that the [[null space]] of $A$ is the set of all vectors $x$ that satisfy $Ax=0$
![](https://i.imgur.com/zamL40z.png)

So, when our system is, 
$$
\dot{x} = A x
$$
1. If $λ_i=0$, then $e^{λ_i t}=1$, so this component remains constant.
2. If $λ_i$​ has a *negative real part*, then $e^{\lambda_i t} \to 0$ as $t→∞$

Thus, all components of $x(t)$ corresponding to eigenvalues with negative real parts decay to zero over time. The only remaining component is the one associated with $λ=0$. And this remaining components in $x$ are located in the [[Null space]] (when $\dot{x} = A x = 0$)

*Example*: The Two-Robot Case

For two robots ($x_1, x_2$):

![](https://i.imgur.com/QAbWSYB.png)


with $A = \begin{pmatrix} -1 & 1 \\ 1 & -1 \end{pmatrix}$:
$$
\text{Null}(A) = \{ x = (\alpha, \alpha) \mid \alpha \in \mathbb{R} \}.
$$

**Interpretation**: the states $x_1$ and $x_2$  evolve into the null-space of $A$.
- Both robots ($x_1, x_2$) converge to the **same position** ($x_1 = x_2 = \alpha$).
- The difference between the robots ($x_1 - x_2$) approaches **0**.

![](https://i.imgur.com/Z09MIwV.png)

Thus, **rendezvous is achieved**, even though the final position ($\alpha$) is unknown. It is somewhere in the [[Null Space]] of $A$

- - -
#### F.2.2) Extending to Multiple Robots

![](https://i.imgur.com/t619aHS.png)

**General Control Law**:
For multiple robots, let each robot $i$ move toward the **centroid** of its neighbors (this is known as the [[consensus equation]]):
$$
\dot{x}_i = -\sum_{j \in \text{Neighbors}(i)} (x_i - x_j).
$$

**Stacked System**:
Stacking all robot positions into a vector $x$, 

![](https://i.imgur.com/9nYiI0J.png)

the system can be written as:
$$
\dot{x} = -Lx,
$$
where $L$ is the **[[Graph Laplacian Matrix]]**, describing the communication structure (who talks to whom).

> [!abstract]- #LearnMore about the  **[[Graph Laplacian Matrix]]**
> 
> ![](https://i.imgur.com/eFogN17.png)
> ![](https://i.imgur.com/RJJUsQp.png)
> ![](https://i.imgur.com/gpjPdte.png)
> ![](https://i.imgur.com/z9slHmm.png)
>
> - - - 
> 
> Video: [https://youtu.be/uTUVhsxdGS8](https://youtu.be/uTUVhsxdGS8)
> <iframe width="560" height="315" src="https://www.youtube.com/embed/uTUVhsxdGS8?si=kG_qGJmbYqdupR7m" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

**Graph Laplacian Properties**:
1. $L$ has:
   - One **zero eigenvalue** ($\lambda_1 = 0$) if the graph is connected.
   - All other eigenvalues are **positive** ($\lambda_2, \lambda_3, \dots > 0$).
2. $-L$ has:
   - One **zero eigenvalue** ($\lambda_1 = 0$).
   - All other eigenvalues are **negative** ($\lambda_2, \lambda_3, \dots < 0$).
   - Therefore the multiple-robot case has *Critical Stability* 
##### F.2.2.1) Null Space of "L" (the rendezvous meeting point)

The **null space** of $L$ determines the consensus value. If the graph is connected:
$$
\text{Null}(L) = \{ x = (\alpha, \alpha, \dots, \alpha) \mid \alpha \in \mathbb{R} \}.
$$

**Key Insight**:
- All agents converge to the same value ($\alpha$).
- This ensures **consensus** (e.g., all robots agree on position).

![](https://i.imgur.com/diVuf25.png)

The corresponding system is **critically stable**, as $-L$ has the necessary eigenvalue properties.

- - -
### F.3) Real-World Implementations

**Practical Example**:- Two robots executing the algorithm in real-time
- Robots align their movement toward consensus.
- The state of the system asymptotically approaches the null space of the system matrix.

![](https://i.imgur.com/2CvTCi3.png)

**Control Design**: Use a simple **PID go-to-goal controller**:
- Robots share relative positions.
- Consensus equations define intermediary goal points.
	 ![](https://i.imgur.com/ttdiy27.png)

![](https://i.imgur.com/RsDCK7s.png)

**Key Result**:
- The robots successfully achieve rendezvous and demonstrate the effectiveness of the consensus equation.

![](https://i.imgur.com/pVNRYt4.png)

**Other Simulation**: In simulation, robots:
  1. Navigate their environment.
  2. Avoid obstacles.
  3. Achieve rendezvous or other formations.

![](https://i.imgur.com/YiyF1uE.png)

- - -
### F.4) Conclusion: Solution to the Rendezvous Problem

1. The rendezvous problem is solved using:
   $$
   \dot{x} = -Lx.
   $$

2. Critical stability ensures convergence to the null space of $L$.

![](https://i.imgur.com/LfkyVZh.png)
More info [here](https://youtu.be/xntgijGja2s?si=vuUC3yvKJHbXNdpK)

4. The [[consensus equation]] can be extended to solve more complex multi-robot tasks, including:
   - Splitting into subgroups.
   - Avoiding obstacles.
   - Discovering missing agents.

![](https://i.imgur.com/YiyF1uE.png)

By building on these foundations, you can design sophisticated algorithms for swarm robotics and network control systems.

- - -
## G) Attempting Linear System Stability with Output Feedback Control: Eigenvalue Analysis (🎦 video 3.7)

> [!todo]- Output Feedback
> Video: [https://youtu.be/HmqOnsRH73w](https://youtu.be/HmqOnsRH73w)
><iframe width="560" height="315" src="https://www.youtube.com/embed/HmqOnsRH73w?si=8DfA3jWtowY1RmQC" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

###  G.1) Recap: Stability and Eigenvalues

 [[Stability of a linear system]] depends on the eigenvalues of its system matrix.

![](https://i.imgur.com/qWJoLRN.png)

- **Asymptotic Stability**: All eigenvalues must have strictly negative real parts.
- **Critical Stability**: At least one eigenvalue has zero real part, and the rest have non-positive real parts.
- **Instability**: Any eigenvalue with a positive real part causes the system to "blow up."

Today, we aim to achieve **asymptotic stability** by designing a feedback controller.
![](https://i.imgur.com/YSwM0RF.png)

- - - -
### G.2) State-Space System and Output Feedback

We start with a linear system in state-space form:
$$
\dot{x} = A x + B u, \quad y = C x,
$$
where:
- $x$: State vector (e.g., position and velocity of a robot),
- $u$: Control input,
- $y$: System output.

**Goal**:
Design a feedback controller that uses the output $y$ to stabilize the system.
![](https://i.imgur.com/59jd58L.png)

- - -
### G.3) Example1: World's Simplest Robot 

We revisit the simple robot system, which is a point mass on a line:

![](https://i.imgur.com/CFcltMC.png)

with the states being, 
![](https://i.imgur.com/mqmLJMI.png)

remember the State Dynamics written in the form, 
   $$
   \dot{x} = Ax + Bu
   $$
then we can obtain the matrices, 
![](https://i.imgur.com/dRCJT5F.png)

which is simply,  
$$
\dot{x} =
\begin{pmatrix}
0 & 1 \\
0 & 0
\end{pmatrix}
x +
\begin{pmatrix}
0 \\
1
\end{pmatrix}
u, \quad
y = \begin{pmatrix}
1 & 0
\end{pmatrix}
x.
$$

**State Variables**:
- $x_1$: Position of the robot. <---- is the output
- $x_2$: Velocity of the robot.
- $u$: Acceleration (control input).

Now our job is to try to find a way to *connect $y$ with $u$*, 
![](https://i.imgur.com/pAaQTI9.png)

#### G.3.1) Idea 1: Create a Simple Position-Based Controller (part1)

**Position-Based Control:**
Our goal is to stabilize the system, meaning we want to drive the state of the robot to zero, or equivalently, to the origin.

![](https://i.imgur.com/xHDPn1n.png)

- If the **position** of the robot ($y$) is **negative** (i.e., the robot is on the left side of the origin), we should apply a **positive input** ($u$) to push the robot to the right.
- Conversely, if $y$ is **positive** (i.e., the robot is on the right side of the origin), we should apply a **negative input** ($u$) to push the robot to the left.

**Behavior:**
- When $y < 0$, $u > 0$: The robot moves toward the origin from the left.
- When $y > 0$, $u < 0$: The robot moves toward the origin from the right.
![](https://i.imgur.com/Duf6t0X.png)

in other words, 
The control input $u$ should be proportional to the negative of the position $y$.
![](https://i.imgur.com/lN56rK7.png)

In general, this simple *proportional* controller can be written mathematically as,
   $$
   u = -K y,
   $$
   where $K > 0$ is a proportional gain.
   *Note*: $K$ is a scalar right now, in the future we will see in which case $K$ can be a matrix gain.

- - -
##### G.3.1.1) How does this Output Feedback change the System Dynamics?

Recall the system is, 
$$
\dot{x} = A x + B u, \quad y = C x,
$$

By applying the control law $u = -K y$, we modify the system dynamics.

1. Recall that the output is:
   $$
   y = C x.
   $$

2. Rewriting the control law $u$  in terms of $x$:
   $$
   u = -K y
   $$
   in terms of $x$,
   $$
   u = -K y = -K (C x),
   $$

  3. Substituting $u = -K (Cx)$ into the state equation:
   $$
   \dot{x} = A x + B u,
   $$
   gives:
   $$
   \dot{x} = A x - B K C x.
   $$

4. Defining the new system matrix:
   $$
   A_{\text{new}} = A - B K C.
   $$

Our next task is to analyze the eigenvalues of $A_{\text{new}}$ to determine the stability of the modified system. 

Or in other words... 
![](https://i.imgur.com/QVffvwk.png)

our task is to choose $K$ such that the eigenvalues of $A_{\text{new}}$ have strictly negative real parts.

- - -
#### G.3.2) Idea 1: Create a Simple Position-Based Controller (part2)

Recall the system is, 
   $$
   \dot{x} = A x + B u
   $$
and now with output feedback, the system is, 
   $$\dot{x} = A x - B K C x$$
in other words, 
$$\dot{x} = A_{new} x $$

Remember that for our simple robot, we chose the **Control Law**:
$$
u = -K y = -K x_1,
$$
where $K > 0$.

Substituting $u$ into the system:
$$
\dot{x} =
\begin{pmatrix}
0 & 1 \\
0 & 0
\end{pmatrix}
x -
\begin{pmatrix}
0 \\
1
\end{pmatrix}
K
\begin{pmatrix}
1 & 0
\end{pmatrix}
x.
$$

 So, our robot system is now, 
   ![](https://i.imgur.com/MkTqc1T.png)

The new system matrix becomes:
$$
A_{\text{new}} =
\begin{pmatrix}
0 & 1 \\
0 & 0
\end{pmatrix}
-
\begin{pmatrix}
0 \\
1
\end{pmatrix}
K
\begin{pmatrix}
1 & 0
\end{pmatrix}
=
\begin{pmatrix}
0 & 1 \\
-K & 0
\end{pmatrix}.
$$

- - -
##### G.3.2.1) Eigenvalue Analysis (Problem with Output Feedback)

To analyze stability, compute the eigenvalues of $A_{\text{new}}$:
$$
\det(A_{\text{new}} - \lambda I) = \det\left(\begin{pmatrix}
-\lambda & 1 \\
-K & -\lambda
\end{pmatrix}\right) = \lambda^2 + K.
$$

The eigenvalues are:
$$
\lambda = \pm j\sqrt{K},
$$
where $j = \sqrt{-1}$.

**Interpretation**:
- The eigenvalues are purely imaginary ($\pm j\sqrt{K}$). The real part is 0.
- The system is **critically stable**, meaning it will oscillate indefinitely.
	![](https://i.imgur.com/CRDxVjy.png)

**Problem with Output Feedback**
Although $K > 0$ stabilizes position, the system oscillates because it does not account for velocity. Specifically:
1. When moving away from the origin, the control input $u$ pushes toward the origin (correct behavior).
2. When moving toward the origin, the control input $u$ continues to push, causing overshoot (oscillatory behavior).

**Insight**:
We need to consider the **full state** ($x_1$ and $x_2$) rather than just the output ($y = x_1$) to achieve asymptotic stability.

- - -
### G.4) A Better Solution: Pole Placement with Full State Feedback

Instead of output feedback ($u = -K y$), we use **state feedback**:
$$
u = -K x,
$$
where $K = \begin{pmatrix} k_1 & k_2 \end{pmatrix}$ includes gains for both position ($x_1$) and velocity ($x_2$).

Substituting into the system:
$$
\dot{x} = (A - B K) x,
$$
with:
$$
A - B K =
\begin{pmatrix}
0 & 1 \\
0 & 0
\end{pmatrix}
-
\begin{pmatrix}
0 \\
1
\end{pmatrix}
\begin{pmatrix}
k_1 & k_2
\end{pmatrix}
=
\begin{pmatrix}
0 & 1 \\
-k_1 & -k_2
\end{pmatrix}.
$$

**Eigenvalue Placement**:
By choosing $k_1$ and $k_2$ appropriately, we can ensure all eigenvalues of $A - B K$ have strictly negative real parts, achieving asymptotic stability.

> [!abstract]- #LearnMore about [[Full State Feedback Control]]
> Video: [https://youtu.be/FXSpHy8LvmY](https://youtu.be/FXSpHy8LvmY "Compartir vínculo")
> <iframe width="560" height="315" src="https://www.youtube.com/embed/FXSpHy8LvmY?si=pVg7BFq3AZKS4cAX" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

- -  -
### G.5) Next Steps: Design State Feedback Gain and Estimate with State Observers

1. In the next lecture, we will:
   - Design state feedback gains ($k_1, k_2$) to place the eigenvalues of $A - B K$ in desired locations.
   - Ensure the system is asymptotically stable.

2. For cases where the full state $x$ is not directly measurable:
   - In [[Module 4 - Linear State-Space Control Design (with Pole Placement and Observers)|Module 4]] we will explore methods to estimate $x$ from $y$ (e.g., using [[state observers]]). 

- - -
## H) Stabilizing the System Using State Feedback (🎦 video 3.8)

> [!todo]- State Feedback
> Video: [https://youtu.be/_wwIP-9_sMo](https://youtu.be/_wwIP-9_sMo "Compartir vínculo")
> <iframe width="560" height="315" src="https://www.youtube.com/embed/_wwIP-9_sMo?si=nIFMJZA5cpYnBJPH" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

### H.1) Recap: Output feedback control and Stability

The key insight from last time was that to stabilize the system, we need the **real parts of the eigenvalues** to be strictly **negative**. 

![](https://i.imgur.com/qWJoLRN.png)

However, we couldn't achieve this using only output feedback because it relied solely on the output $y$ and ignored the full state information $x$.

> [!warning] Output Feedback
> ![](https://i.imgur.com/CRDxVjy.png)
>
>The eigenvalues are:
>$$
>\lambda = \pm j\sqrt{K},
>$$
>where $j = \sqrt{-1}$.

Today, we assume access to the **full state** $x$ and design a **state feedback controller**. 

![](https://i.imgur.com/yhWyHle.png)

Let's get started!

- - -
### H.2) State Feedback Control Law

1. The state-space representation of the system is:
$$
   \dot{x} = A x + B u,
   $$
   where $x$ is the state vector and $u$ is the control input.

2. We propose the following **state feedback control law**:
$$
   u = -K x,
   $$
   where $K$ is a matrix of feedback gains. This matrix determines how strongly we react to each state variable.

3. Substituting $u = -K x$ into the system dynamics:
   $$
   \dot{x} = A x + B u = A x + B (-K x),
   $$
   simplifies to:
   $$
   \dot{x} = (A - B K) x.
   $$

4. The new system matrix:
   $$
   \hat A_{} = A - B K,
   $$
   is called the **[[closed-loop dynamics matrix]]**. 
   
Our task is to design $K$ such that all eigenvalues of $\hat A_{\text{}}$ have strictly negative real parts to achieve **asymptotic stability**.
![](https://i.imgur.com/HQlJbcT.png)

- - -
### H.3) Example: State Feedback for the Simplest Robot

Let's revisit the simplest robot system, which is a point mass on a line:

![](https://i.imgur.com/CFcltMC.png)

with the states being, 
![](https://i.imgur.com/mqmLJMI.png)

remember the State Dynamics written in the form, 
   $$
   \dot{x} = Ax + Bu
   $$
then we can obtain the matrices, 
![](https://i.imgur.com/dRCJT5F.png)

Its dynamics are:
$$
\dot{x} = 
\begin{pmatrix}
0 & 1 \\
0 & 0
\end{pmatrix} x + 
\begin{pmatrix}
0 \\
1
\end{pmatrix} u.
$$

Here, $x$ represents the position and velocity of the robot:
- $x_1$: Position
- $x_2$: Velocity

The control input $u$ is the acceleration.

#### H.3.1) Designing the Feedback Gain

For this system:
- $A = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$,
- $B = \begin{pmatrix} 0 \\ 1 \end{pmatrix}$.

If we set:
$$
K = \begin{pmatrix} k_1 & k_2 \end{pmatrix},
$$
then the closed-loop dynamics matrix becomes:
$$
\hat A_{\text{}} = A - B K = 
\begin{pmatrix}
0 & 1 \\
0 & 0
\end{pmatrix}
-
\begin{pmatrix}
0 \\
1
\end{pmatrix}
\begin{pmatrix}
k_1 & k_2
\end{pmatrix}.
$$

Simplifying:
$$
\hat A_{\text{}} =
\begin{pmatrix}
0 & 1 \\
-k_1 & -k_2
\end{pmatrix}.
$$
in other words, closed loop dynamics of the system is now the following, 
![](https://i.imgur.com/yqQCYtK.png)

- - -
#### H.3.2) Analyzing the System with Specific Gains (Trial-and-Error)

In [[Module 4 - Linear State-Space Control Design (with Pole Placement and Observers)|Module 4]], we will pick gains in a systematic manner, but for now let's do trial & error, 

**Case 1: $k_1 = 1$, $k_2 = 1$**
For $k_1 = k_2 = 1$, the closed-loop matrix becomes:
$$
\hat A_{\text{}} =
\begin{pmatrix}
0 & 1 \\
-1 & -1
\end{pmatrix}.
$$

The eigenvalues of this matrix can be computed (e.g., using MATLAB or by solving the [[characteristic equation]]) and are:
$$
\lambda_{1, 2} = -0.5 \pm j 0.866
$$

- The real part of both eigenvalues is $-0.5$, which is **strictly negative**, so the system is **asymptotically stable**!!!!!
- The imaginary part ($\pm j 0.866$) indicates the presence of **damped oscillations** in the system's response.
	![](https://i.imgur.com/cSHTzxC.png)


**Case 2: $k_1 = 0.1$, $k_2 = 1$**
Now, let’s reduce $k_1$ to $0.5$ (less aggressive reaction to position). 

> [!summary] *Note*: comparison with a [[PD Controller]]
> $k_1$ tells me how much I react to **position** and $k_2$ tells me how much I react to **Velocity**.
>$$
>K = \begin{pmatrix} k_1 & k_2 \end{pmatrix},
>$$
>You can almost think of this as a [[PD regulator]] because $P$ is the position in this case and $D$ is the derivative of position which is velocity and that's what $K_2$ is is affecting.

The closed-loop matrix becomes:
$$
\hat A_{\text{}} =
\begin{pmatrix}
0 & 1 \\
-0.1 & -1
\end{pmatrix}.
$$

The eigenvalues of this matrix are:
$$
\lambda_{1, 2} = -0.8873, -0.1127.
$$

- Both eigenvalues are **real** and **strictly negative**, so the system is **asymptotically stable**!!!!!
- No imaginary components mean there are **no oscillations** in the system response!!
- However, the response becomes **slower** compared to the first case......
	![](https://i.imgur.com/FvAmEit.png)

- - -
##### H.3.2.1) Key Observations: Eigenvalues and Behavior

1. **Eigenvalues Determine Behavior**:
   - **Negative real parts**: System is stable.
   - **Imaginary components**: Oscillations are present.
   - **Smaller negative real parts**: Slower response.
   - **Larger negative real parts**: Faster response.

2. **Trade-offs in Design**:
   - Increasing $k_1$ and $k_2$ reduces oscillations but may slow down the system.
   - Decreasing $k_1$ and $k_2$ can speed up the response but might introduce instability or excessive oscillations.

3. **Dimensional Analysis**:
   - For $x \in \mathbb{R}^n$ and $u \in \mathbb{R}^m$, the feedback gain $K$ must have dimensions $m \times n$.

- - -
### H.4) Next Steps: Goals for Module 4

In the next module:
- We’ll explore systematic methods to choose $K$ to achieve desired eigenvalues for the closed-loop dynamics.
- We’ll address how to estimate $x$ from $y$, enabling state feedback in scenarios where only output measurements are available.

For now, we have seen that **state feedback control** is a powerful method for stabilization, provided we have full access to the system state $x$.

- - - 
## I) Glue Lecture 3 - Systems and State-Space Representation (🎦 video 3.9)

> [!todo]- Glue Lecture 3
> Video: https://youtu.be/WbrwAbuWVNk?si=Ape24cfFP03WeoSe
> <iframe width="560" height="315" src="https://www.youtube.com/embed/WbrwAbuWVNk?si=uiUT1hfztncy883P" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

### I.1) Systems Overview - What is a System? 

In this course, we define **systems** by how **inputs** relate to **outputs**. 

![](https://i.imgur.com/tIJEH3w.png)

This is represented by the state-space form:

![](https://i.imgur.com/cRb8zbX.png)

$$
\dot{x} = A x + B u, \quad y = C x,
$$

where:
- $x$ is the state vector,
- $u$ is the input,
- $y$ is the output,
- $A, B, C$ are system matrices.

The goal is to:
1. **Understand inputs and outputs** and their relationship to the system.
2. Convert a second-order system into state-space form.
3. Linearize a nonlinear second-order system.

- - -
### I.2) Example 1: Converting a Linear Second-Order System to State-Space Form

![](https://i.imgur.com/5R8RoYv.png)

Given a [[second-order differential equation]]:
$$
m \ddot{f} = \alpha \dot{f} + \beta f + c p,
$$

> [!example]- *Note*: this could represent several systems like...
![](https://i.imgur.com/vJ0b3So.png)
>
![](https://i.imgur.com/ocyrWGj.png)
>
![](https://i.imgur.com/QLUXPMu.png)

in general we can see that:
- $f$ is the output (e.g. position),
- $p$ is the input (e.g. a control force).

#### I.2.1) Step 1: Choose State Variables & define Inputs and Outputs

We select:
- $x_1 = f$ (position),
- $x_2 = \dot{f}$ (velocity).

![](https://i.imgur.com/iDfbMxa.png)

#### I.2.2) Step 2: Rewrite Second-Order as a pair of First-Order Equations

Using the definitions of $x_1$ and $x_2$,
$$
\dot{f} = \dot{x}_1 = x_2,
$$
$$
\ddot{f} = \dot{x}_2 = \frac{\beta}{m} x_1 + \frac{\alpha}{m} x_2 + \frac{c}{m} u.
$$
in other words, 
![](https://i.imgur.com/swbpVwj.png)

#### I.2.3) Step 3: Represent in State-Space Form

The equations can be expressed as:
$$
\dot{x} = A x + B u
$$
where:
$$
A = \begin{pmatrix} 0 & 1 \\ \frac{\beta}{m} & \frac{\alpha}{m} \end{pmatrix}, \quad
B = \begin{pmatrix} 0 \\ \frac{c}{m} \end{pmatrix}.
$$

The output equation $y = f = x_1$ can be written as:
$$
y = C x,
$$
where:
$$
C = \begin{pmatrix} 1 & 0 \end{pmatrix}.
$$

Thus, the system is represented in state-space form:
$$
\dot{x} = \begin{pmatrix} 0 & 1 \\ -\frac{\beta}{m} & -\frac{\alpha}{m} \end{pmatrix} x + \begin{pmatrix} 0 \\ \frac{c}{m} \end{pmatrix} u,
$$
$$
y = \begin{pmatrix} 1 & 0 \end{pmatrix} x.
$$

- - -
### I.3) Example 2: Linearizing a Nonlinear System

Consider a [[nonlinear second-order differential equation]]:
$$
\ddot{z} = \gamma \dot{z} + l z^2 + c \tau
$$

> [!example]- *Note*: examples of other [[non-linear systems]]
> ![](https://i.imgur.com/9m0VFyE.png)
> more [info](https://youtu.be/e7FdAIDFgKs?si=JCfCuamp4WzL6ON3)
> 
> ![](https://i.imgur.com/uUnd9zq.png)
> more [info](https://youtu.be/efvT2iUSjaA?si=VSm1qAbukQuoo0J7)
> 
> ![](https://i.imgur.com/iJr7aqF.png)
> more [info](https://youtu.be/cdcgeg2IBt8?si=n2p0fxLBqzMegB6C)

Now we need linearize it around an equilibrium point $x = 0$ (meaning at $z_0 = 0$ and $\dot{z}_0 = 0$)
![](https://i.imgur.com/Riz7glt.png)

#### I.3.1) Step 1: Choose State Variables & define Inputs and Outputs

We select:
- $x_1 = z$ (position),
- $x_2 = \dot{z}$ (velocity).

![](https://i.imgur.com/rnLTOaw.png)

#### I.3.2) Step 2: Rewrite Second-Order as a pair of First-Order Equations

Using the state variables:
$$
\dot{x}_1 = x_2,
$$
$$
\dot{x}_2 = -\frac{\gamma}{m} x_2 - \frac{l}{m} x_1^2 + \frac{1}{m} u.
$$
in other words,
![](https://i.imgur.com/kKYXJYb.png)

#### I.3.3) Step 3: Linearize Around an Operating Point (use the Jacobian Matrix)

At the operating point $(x_1, x_2) = (0, 0)$, we use the [[Jacobian Matrix]], 

![](https://i.imgur.com/ZjDBjxw.png)

where, 
- $f_1 = \dot x_1$
- $f_2 = \dot x_2$

![](https://i.imgur.com/VUtDOxM.png)
*Notice*: the nonlinear term $x_1^2$ vanishes. 

we do the same with $B$, 
![](https://i.imgur.com/L3Lt3KX.png)

The linearized equations become:
$$
\delta\dot{x}_1 = \delta x_2,
$$
$$
\delta \dot{x}_2 = (\gamma) \delta x_2 + (c) \delta u.
$$
#### I.3.4) Step 4: Represent in State-Space Form

Now we have a Linearized system around the Operating Point: $z_{o} = 0$, $\dot{z}_{o} = 0$, $u_{o} = 0$. 
$$ \delta \dot{x} ≈ A \delta x + B \delta u, \quad \delta y ≈ C \delta x $$
where:
$$
A = \begin{pmatrix} 0 & 1 \\ 0 & \gamma \end{pmatrix}, \quad
B = \begin{pmatrix} 0 \\ c \end{pmatrix}.
$$
$$
C = \begin{pmatrix} 1 & 0 \end{pmatrix}.
$$

and $δx,δu,δy$ are the difference with respect to the Operating Point. 

we can expand this model like this, 
$$
\delta\dot{x} = \begin{pmatrix} 0 & 1 \\ 0 & \gamma \end{pmatrix} \delta x + \begin{pmatrix} 0 \\ c \end{pmatrix} \delta u,
$$
$$
\delta y = \begin{pmatrix} 1 & 0 \end{pmatrix} \delta x
$$

- - -
### I.4) Key Insights about Module 3

1. **State-Space Representation**:
   - Convert second-order differential equations into first-order form.
   - Identify the matrices $A, B, C$ for state-space representation.

2. **Linearization**:
   - Linearize nonlinear systems around a specific operating point.
   - Compute the $A$-matrix by taking partial derivatives with respect to the state variables.

3. **Matrix Dimensions**:
   - Ensure consistency in dimensions when setting up $A, B, C$.

- - - -- 
## J) Programming and Simulation: Go-to-Goal Controller (🎦 video 3.10)

Video: [https://youtu.be/5ZFk8MJsJeg](https://youtu.be/5ZFk8MJsJeg)
 <iframe width="560" height="315" src="https://www.youtube.com/embed/5ZFk8MJsJeg?si=z6mq1W57l7kuYUOx" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

### J.1) Overview: Go-to-Goal Controllers

This lecture focuses on **Go-to-Goal (GTG) Controllers**, used to steer mobile robots from **Point A** to **Point B**.

In this week’s programming assignments, you will implement a **PID-based Go-to-Goal controller**. 

This involves:
1. Implementing **Proportional (P)**, **Integral (I)**, and **Derivative (D)** terms of the PID controller.
2. Adjusting the gains for **optimal performance**.

 **Key Notation**:

![](https://i.imgur.com/w6jm4K6.png)

- **Robot's state**:
  - Position: $(x, y)$
  - Orientation: $\theta$ (angle with respect to the $x$-axis)

- **Goal's state**:
  - Position: $(x_g, y_g)$

- **Vector to Goal**:
  - $\vec{u}_{gtg}$: Vector from the robot to the goal.
  - Orientation of $\vec{u}_{gtg}$: $\theta_g$ (angle with respect to the $x$-axis)

- - -
### J.2) Controller Design (Go-To-Goal)

- The **linear velocity** of the robot is kept **constant**.
- The **angular velocity** ($\omega$) is computed using a PID controller to steer the robot towards the goal.

![](https://i.imgur.com/9vVD7Bi.png)

![](https://i.imgur.com/QZafvhJ.png)

### H.3) PID Controller Implementation (Key Variables)

1. **Memory for PID terms**:
   - `accumulated_error (E_k)`: Tracks the total error for the **Integral** term.
   - `previous_error (e_k_1)`: Tracks the error from the previous step for the **Derivative** term.

![](https://i.imgur.com/nI8uJFG.png)

![](https://i.imgur.com/Y98OQdK.png)

2. **Gains for PID terms**:
   - `kp`: Proportional gain.
   - `ki`: Integral gain.
   - `kd`: Derivative gain.

![](https://i.imgur.com/gKDtRoF.png)

- - -
#### J.3.1) Skeleton Code for `execute` Function

![](https://i.imgur.com/8CGAwcw.png)

The **`execute` function** in `GoToGoal.m` is responsible for:
1. Calculating the heading to the goal and the **error** between the robot’s orientation ($\theta$) and the desired heading ($\theta_g$).
2. Computing the PID terms and combining them to calculate $\omega$ (angular velocity).
3. Saving the error values for the next step.

![](https://i.imgur.com/mFyZP7b.png)

![](https://i.imgur.com/chxJgz6.png)

![](https://i.imgur.com/9lxAzrb.png)

*Code Block*: 
```matlab
function [v, w] = execute(obj, x, y, theta, xg, yg, linear_velocity)
    % 1. Compute the heading to the goal
    theta_g = atan2(yg - y, xg - x); % Angle to goal
    error = theta_g - theta;         % Orientation error

    % Normalize the error
    error = atan2(sin(error), cos(error));

    % 2. Compute the PID terms
    proportional_term = obj.kp * error;

    % Integral term (update accumulated error)
    obj.accumulated_error = obj.accumulated_error + error;
    integral_term = obj.ki * obj.accumulated_error;

    % Derivative term (calculate difference with previous error)
    derivative_term = obj.kd * (error - obj.previous_error);

    % 3. Compute angular velocity
    w = proportional_term + integral_term + derivative_term;

    % 4. Save errors for next step
    obj.previous_error = error;

    % Output linear velocity and angular velocity
    v = linear_velocity;
end
```

- - -
### J.4) Demo: PID Controller Behavior

#### J.4.1) Desired vs. Actual Behavior (Output Graph)

Example graph output:
- Small oscillations are acceptable, but they should dampen over time.
- Blue line should nearly match the red line

![](https://i.imgur.com/4gmKJUs.png)
- **Red dashed line**: Desired orientation ($\theta_g$) to the goal.
- **Blue solid line**: Actual orientation ($\theta$) of the robot.

**Key objectives**:
1. Minimize the difference between the **blue** and **red** lines.
2. Adjust gains to:
    - Minimize overshoot.
    - Reduce oscillations.
    - Ensure stability.

- - -
#### J.4.2) How to Stop the Robot at the Goal: Stop Condition and Goal Adjustment

- **Stopping Condition**:
    - Robot stops when it gets near the goal.
    - This condition is included in the provided code.

![](https://i.imgur.com/StO9yVq.png)

- **Adjusting Goal Position**:
    - Modify the `goal` variable in the **Constructor** of the `Supervisor` class:
        ```matlab
        obj.goal = [-1, 1]; % Example: Set goal at (-1, 1) in meters
        ```
![](https://i.imgur.com/KPq1ih2.png)

- - -
### J.5) Summary: Mobile Robot Go-To-Goal Controller - PID

1. **Implementing PID**:
    - Implement all three PID terms in the `execute` function.
    - Use memory variables to track errors for the **Integral** and **Derivative** terms.
2. **Testing and Optimization**:
    - Test your controller with the provided stop condition and adjustable goal.
    - Tune the PID gains (`kp`, `ki`, `kd`) to achieve minimal overshoot and smooth performance.
3. **Expected Results**:
    - The robot should steer smoothly to the goal with minimal oscillations and overshoot.
    - The angular velocity ($\omega$) computed by the PID controller aligns the robot's orientation with the desired goal direction.

- - -
## K) Hardware Notes (🎦 video 3.11)

Video: [https://youtu.be/-jjnv6qkQ_8](https://youtu.be/-jjnv6qkQ_8)
<iframe width="560" height="315" src="https://www.youtube.com/embed/-jjnv6qkQ_8?si=BXqkXW1qcFxAdVoV" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

- - - - 

[[Module 1 - Introduction to Controls and Dynamical Models|🔙 Previous Part]] | [[Module 4 - Linear State-Space Control Design (with Pole Placement and Observers)|Next Part 🔜]]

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

