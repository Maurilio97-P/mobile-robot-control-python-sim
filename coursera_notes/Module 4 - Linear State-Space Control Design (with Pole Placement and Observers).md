---
type: module
---
![](https://i.imgur.com/pb2N7J7.png)

#Physics #Engineering #Robotics #Control_Theory #Linear_Algebra #Math 

[[Module 3 - Introduction to Linear State-Space Control Theory|🔙 Previous Part]] | [[Module 5 - Hybrid Systems (Automata behavior) --- (TO DO)|Next Part 🔜]]

[[ℹ️ Control Of Mobile Robots by GeorgiaTech (MOC)| ↩️ Go Back]]

**Table of Contents:**
```toc 
```

- - - 
## A) State-Feedback Control Using Pole Placement (Point Mass Example) - (🎦 video 4.1)

> [!todo]- Stabilizing the Point Mass
> Video: [https://youtu.be/S4WZTmEnbrY](https://youtu.be/S4WZTmEnbrY "Compartir vínculo")
> <iframe width="560" height="315" src="https://www.youtube.com/embed/S4WZTmEnbrY?si=55A8tjWfZb8HCyUI" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

**Introduction and Motivation:**
Welcome to module four of the course **Control of Mobile Robots**.

In the previous module, we studied **[[linear systems]]**, 

![](https://i.imgur.com/tIJEH3w.png)

where they come from, 
![](https://i.imgur.com/fJw1bFm.png)

and how to control them.  

![](https://i.imgur.com/59jd58L.png)

By the end, we were even able to design a **state-feedback controller** that stabilizes a point mass.

![](https://i.imgur.com/geBLvoz.png)

![](https://i.imgur.com/yqQCYtK.png)

At the same time, this success felt slightly uncomfortable.

The reason is that:
- Our controller design assumed access to the **state** $x$
- In reality, we usually only have access to the **output** $y$
    

This creates a dilemma:

> We seem to need $x$ to design the controller, but we only measure $y$.

This module is devoted to:
1. Making control design more **systematic**
2. Understanding how to overcome this paradox of needing $x$ but only having $y$
    

---
### Problem Setup: Linear System and the Dilemma

Consider a general linear system:  
$$  
\dot{x} = A x + B u  
$$  
$$  
y = C x  
$$

The dilemma remains:
- Stability analysis and controller design require $x$
- Measurements only give us $y$
    

---
#### Overall Strategy of the Module

The strategy for this entire module is as follows:

1. **Ignore the fact that we do not have $x$**
    
2. Design a controller **as if the full state were available**
    
3. Later, figure out how to reconstruct or estimate the state from measurements
    

This lecture focuses only on **step 1**:  
designing a controller assuming we have access to $x$.

---
### State Feedback Control (using Pole Placement)

We return to our familiar **point mass system**:  
$$  
\dot{x} = A x + B u  
$$

![](https://lh3.googleusercontent.com/d/1A0QXJQ9ZN4Axa2a8NM8c_BazSwy1ggs4)

State feedback means choosing the control input as:  
$$  
u = -Kx  
$$

Here:
- $K$ is a $1 \times 2$ matrix
- $K = [k_1 ;; k_2]$
    
![](https://lh3.googleusercontent.com/d/18SdYB85hPApHtHhWOxD_MxHILbwZ626f)

Interpretation:
- $k_1$ multiplies the **position**
- $k_2$ multiplies the **velocity**
    

We already know from earlier examples that adjusting these gains can make the system behave well.

The key question now is:

> How do we systematically choose $K$?

---
#### Pole Placement: Core Idea

Substituting $u = -Kx$ into the system gives the **closed-loop dynamics**:  
$$  
\dot{x} = (A - BK)x  
$$

![](https://lh3.googleusercontent.com/d/1QtcGc3LgimQ97D6S6WXrDd0yaMF_S_EN)

The idea of **pole placement** is simple but powerful:

- We choose $K$ such that the **eigenvalues** of $(A - BK)$ are *exactly where we want them*
    

Eigenvalues are often referred to as **[[poles]]** of the system.

For *stability*, we want:
- All poles to have **negative real parts**
    ![](https://i.imgur.com/qWJoLRN.png)

---
#### Eigenvalues and the Characteristic Equation

For any square matrix $M$, eigenvalues are defined via the **[[characteristic equation]]**:  
$$  
\det(\lambda I - M) = 0  
$$

The values of $\lambda$ that solve this equation are the **eigenvalues** of $M$.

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

---

**Example: 2×2 Matrix**

Let:  
![](https://lh3.googleusercontent.com/d/1rJKmpsHmSmRooDQIxUyxRmUS_bvddAb9)

Then:  
![](https://lh3.googleusercontent.com/d/1cSQ2NVw1iTL76wztjhCjxUVb6nPyM9gM)

The determinant is:  
![](https://lh3.googleusercontent.com/d/1-KVk4TwEGQXM_GAPdl54n2ynOZr3GyKV)

Setting this equal to zero yields a **second-order polynomial** in $\lambda$.

![](https://lh3.googleusercontent.com/d/1RUzbd-2yluJ9KooJXZVzMP2hSyRFC2NY)

---
##### Avoiding Explicit Eigenvalue Computation

Solving this quadratic explicitly is possible, but messy and unnecessary.

![](https://lh3.googleusercontent.com/d/1yNIJLfjzZ9t8dIQl4fuIKormQqlg_yxS)

here are the two eigenvalues, 

![](https://lh3.googleusercontent.com/d/1Nkh7k-MKTcwEaD4wY85lCy1xhMDSE9p5)

but we can avoid using this with the following trick...

The **Fundamental Theorem of Algebra** tells us:
> The roots of a polynomial are completely determined by its coefficients.

This means:
- We do not need to compute eigenvalues explicitly
- *We only need to match the coefficients of the characteristic polynomial*
    

---
#### Example: Closed-Loop Characteristic Polynomial

Returning to the point mass system, 

![](https://lh3.googleusercontent.com/d/1A0QXJQ9ZN4Axa2a8NM8c_BazSwy1ggs4)

with:  
$$  
u = -Kx  
$$
![](https://lh3.googleusercontent.com/d/1QtcGc3LgimQ97D6S6WXrDd0yaMF_S_EN)

the closed-loop dynamics become:  
$$  
\dot{x} = (A - BK)x  
$$

Substituting the matrices and computing $A - BK$ gives:  
![](https://lh3.googleusercontent.com/d/16xniX0MbPqfF61Ok49oKGDqTskKBjP2g)

---
##### Step1) Use the Characteristic Equation

The characteristic equation of the closed-loop system is:  
$$  
\det(\lambda I - (A - BK)) = 0  
$$
we do a bit of matrix addition and substraction, 
![](https://lh3.googleusercontent.com/d/1KPVFWsCTrWzYY2o2ATj-qgYgKCu-UUtl)

and then we compute the determinant, 
![](https://lh3.googleusercontent.com/d/17wrJJXyZhvwC50a_aH38p5IdHLsmiHB1)

Computing this determinant yields:  
$$  
\lambda^2 + k_2 \lambda + k_1 = 0  
$$

*But*... Only the **coefficients** matter!!

![](https://lh3.googleusercontent.com/d/1UNDyr61XUVREdUggo1F8ayZuetv2QTy6)

Now we can choose our **favorite eigenvalues** and get a *Desired Characteristic Polynomial*...

---
###### Choosing Desired Eigenvalues

Now we choose our **favorite eigenvalues** — the ones we want the system to have.

Suppose we choose:  
$$  
\lambda_1 = -1,\quad \lambda_2 = -1  
$$

These values:
- Have negative real parts
- Are simple and convenient
    

---
##### Step2) Get the Desired Characteristic Polynomial

*In general*: 
![](https://lh3.googleusercontent.com/d/1EPcsBYl0Oeq_UfXXdhTgi6-2qYKZlv52)

*Example*: 
Suppose we choose:  
$$  
\lambda_1 = -1,\quad \lambda_2 = -1  
$$

The characteristic polynomial corresponding to these eigenvalues is:  
$$  
(\lambda + 1)(\lambda + 1)  
$$

Expanding:  
$$  
\lambda^2 + 2\lambda + 1  
$$

---
##### Step3) Match the Coefficients

Now we simply **match coefficients** with the actual characteristic equation:  
$$  
\lambda^2 + k_2 \lambda + k_1  
$$

![](https://lh3.googleusercontent.com/d/1vFw-3FJosshoqQRfnGhHtves0ano1N3m)

Comparing terms:
- $k_2 = 2$
- $k_1 = 1$
    

---

### Final State Feedback Controller

The state feedback gain is:  
$$  
K = [1 ;; 2]  
$$
![](https://lh3.googleusercontent.com/d/1MIv7BetJ8kPDzMOUz9LeMTvNYZ1Uefo9)

The control law becomes:  
$$  
u = -Kx = -x_1 - 2x_2  
$$

Substituting this into the original system:  
$$  
\dot{x} = A x + B u  
$$

results in a **closed-loop system with eigenvalues exactly at $-1$**.

The point mass is now **asymptotically stable**.

---
### Key Takeaway (State Feedback and Pole Placement)

- Pole placement allows us to **directly choose system behavior**
    
- We design $K$ by matching polynomial coefficients
    
- No explicit eigenvalue computation is required
    
- This completes the control design assuming full state access
    

In the next steps of the video, we will address the remaining questions:
> 1) Is pole placement always possible? 
> 2) How do we implement this when we only measure $y$ and not $x$?

---
- - - 
## B) Designing State-Feedback Gains via Pole Placement (🎦 video 4.2)

> [!todo]- Pole-Placement
> Video: [https://youtu.be/5tWhOK8Klo0](https://youtu.be/5tWhOK8Klo0 "Compartir vínculo")
> <iframe width="560" height="315" src="https://www.youtube.com/embed/5tWhOK8Klo0?si=klTAzL8C3dK323Tz" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

**Recap and Goal of This Lecture**:
In the previous lecture, we saw that for the **point mass robot**, it was possible to choose the eigenvalues of the **closed-loop system** so that they matched a set of **desired eigenvalues**.

![](https://lh3.googleusercontent.com/d/1A0QXJQ9ZN4Axa2a8NM8c_BazSwy1ggs4)

![](https://lh3.googleusercontent.com/d/1MIv7BetJ8kPDzMOUz9LeMTvNYZ1Uefo9)

In this lecture, the goal is to:
- Generalize this idea to **arbitrary linear systems**
- Understand when pole placement **is possible**
- Understand how to **choose desired eigenvalues**
- Avoid heavy determinant computations when systems get large
    

The core philosophy remains the same:

> Pick control gains such that the **actual closed-loop eigenvalues** become equal to the **desired eigenvalues**.

---
### General Pole Placement Idea

Consider the *closed-loop system* obtained from state feedback:  
$$  
\dot{x} = (A - BK)x  
$$

The characteristic equation of the closed-loop system is:  
$$  
\det(\lambda I - (A - BK)) = 0  
$$

Suppose that after computing this determinant, we obtain a polynomial in $\lambda$.

![](https://lh3.googleusercontent.com/d/1sYg8m5nKsx5oXrYhe0k7cPMDIsmnLEg4)

Separately, we imagine a **desired characteristic equation** corresponding to the eigenvalues we would like the system to have.

![](https://lh3.googleusercontent.com/d/18we5ilhmwwcvSEg1qGgHnWSjZjTOpFJp)

The procedure is then:

- Write down the actual characteristic polynomial (DONE)
    
- Write down the desired characteristic polynomial (DONE)
    
- **Match the coefficients**
    ![](https://lh3.googleusercontent.com/d/1Y0fbl0xD89h2hBgDd4QeKj9swf_SogAX)

The unknowns in these equations are the control gains contained in $K$.

---

### Key Questions About Pole Placement

At this point, three natural questions arise:

1. Is pole placement **always possible**?
    
2. How do we choose the **desired eigenvalues**?
    
3. Do we really need to compute large determinants?
    

---

#### Question 1: Is Pole Placement Always Possible?

Unfortunately, pole placement is **not magic**.

It is **not always possible** to assign eigenvalues arbitrarily.

Whether or not pole placement works depends on a fundamental system property called **controllability**.

If the system does not have enough control authority:

- No choice of $K$ can place the poles where we want
    
- In extreme cases, we cannot stabilize the system at all
    

This limitation will be explored in more detail later.

---

#### Question 2: Choosing Desired Eigenvalues

There is no universal recipe that says:

> “These are the eigenvalues you should pick.”

Choosing eigenvalues is both:

- An **engineering art**
    
- A **scientific trade-off**
    

Ultimately, system performance is determined by these choices.

---

#### Question 3: Practical Computation Using MATLAB

Although determinants become painful to compute for higher-order systems, we do not need to do this manually.

In MATLAB, pole placement can be performed using:

```
K = place(A, B, P)
```

where:

- $A$ and $B$ are the system matrices
    
- $P$ is a vector containing the desired eigenvalues
    ![](https://lh3.googleusercontent.com/d/1mkpDMDYW9N-8fRd83QAd4UDc8FhJscng)

MATLAB computes the appropriate gain matrix $K$ automatically.

---
### Example of Failure: Lack of Controllability in a 2×2 System

Consider a system:  
$$  
\dot{x} = A x + B u  
$$

where:
- $A$ is $2 \times 2$
- $B$ is $2 \times 1$
    
![](https://lh3.googleusercontent.com/d/17B-vVmZHZE7pA0158HJvkjUtONr5daXd)

For the feedback law $u = -Kx$:

![](https://lh3.googleusercontent.com/d/1tgh7BEJ6-9YZvHOPi-0XGfrIJ5iUm0bC)

- $K$ must be $1 \times 2$ so that matrix dimensions match
    

---
#### Step1) Characteristic Equation of the closed loop system

After computing:  
$$  
\det(\lambda I - (A - BK))  
$$
![](https://lh3.googleusercontent.com/d/10bmqsZ4VHGGB8mjmxIcPhl3EGvNXPOt7)

we obtain a second-order polynomial with:
- A coefficient in front of $\lambda$
- A constant coefficient
    ![](https://lh3.googleusercontent.com/d/1whiKC-yG1GccAdf0mHCVDKOsuxTbxNhi)

These coefficients depend on the components of $K$.

---
#### Step2) Desired Eigenvalues (facing Lack of Controllability)

Suppose we want to place both eigenvalues at:  
$$  
\lambda = -1  
$$

The desired characteristic polynomial becomes:  
$$  
(\lambda + 1)^2  
$$
![](https://lh3.googleusercontent.com/d/1ZZFNhnMqIYmTgeT_T0Lz-vc1LAbtye90)

Matching coefficients leads to two equations:
- One equation from the $\lambda$ term
- One equation from the constant term
    
![](https://lh3.googleusercontent.com/d/1ZBEcgg0xiK3CpQvnuND_iwI9w4tiwdf-)

In this example, the equations reduce to:  
$$  
k_1 + k_2 = 5  
$$  
and  
$$  
k_1 + k_2 = 1  
$$

This is impossible!

The same quantity cannot equal two different numbers at once.

This failure indicates a **lack of [[controllability]]**.

When a system is not controllable:

- Pole placement fails
    
- We cannot force the system to behave as desired
    

---
### Note: Properties of Desired Eigenvalues

When choosing eigenvalues, several important rules apply.

#### Complex Eigenvalues (always come in conjugate pairs)

If an eigenvalue has the form:  
$$  
\sigma + j\omega  
$$

then its **complex conjugate**:  
$$  
\sigma - j\omega  
$$

must also be an eigenvalue.

Complex eigenvalues always come in conjugate pairs.

---

#### Stability Requirement (negative real part needed)

For **asymptotic stability**, all eigenvalues must satisfy:  
$$  
\Re(\lambda) < 0  
$$

---
#### Oscillations (imaginary parts cause "oscillations")

- Imaginary parts cause **oscillations**
    
- Purely real eigenvalues produce **non-oscillatory** behavior
    

If oscillations are undesirable:

- Choose purely real eigenvalues
    

---
#### Rate of Convergence (small guy dominates)

The **rate of convergence** is dominated by the eigenvalue **closest to the imaginary axis**.

This eigenvalue determines:

- How fast the system stabilizes
    
![](https://lh3.googleusercontent.com/d/1KanVvwOW5HZ3Z79KJvF_ScUlihjRZ4jB)

---
#### Trade-Off Between Speed and Control Effort

If all eigenvalues are placed very far left, for example:  
$$  
\lambda = -10^6  
$$

then:
- The system becomes extremely fast
- *but...* Control inputs become very large
    

In practice:
- Actuators saturate
- Such designs are physically infeasible
    ![](https://lh3.googleusercontent.com/d/1W1jP76OvUgB9o7bMEzSNyAI5bPoL9GA6)

Therefore, eigenvalue selection must balance:
- Speed of convergence
- Magnitude of control signals
    

---
### MATLAB Demonstrations

![](https://lh3.googleusercontent.com/d/1RS75K48CRfAtj9PYJKD5t7x12AK5GueB)
![](https://lh3.googleusercontent.com/d/1vdbpB-HunaFQZZbf_2LgvmyUGvGtuRwV)

#### Ex1: Oscillatory Response

Choosing a complex conjugate pair:  
$$  
\lambda = -0.5 \pm j  
$$

produces:
- Slow convergence
- Oscillatory behavior
    
![](https://lh3.googleusercontent.com/d/1GfGQeDxlSDVgBftQDHAanEeLLMCqXpGF)

The real part determines the decay rate.

---
#### Ex2: Faster Oscillatory Response

Increasing the magnitude of the real part while keeping the imaginary part:  
$$  
\lambda = -1 \pm j  
$$

results in:
- Faster convergence
- Oscillations still present
    
![](https://lh3.googleusercontent.com/d/1oSm5fud7SUB3LpPjBxGPQm4zfMrdLS1g)

---

#### Ex3: Non-Oscillatory Response

Choosing purely real eigenvalues:  
$$  
\lambda = -0.5,\ -0.6  
$$

produces:
- No oscillations
- Smooth decay to zero
    
![](https://lh3.googleusercontent.com/d/1fM1bUPIJkBGfCixI3Wt8u1NkMCE5Xi-g)

---
#### Ex4: Very Fast Response

Choosing:  
$$  
\lambda = -5,\ -4  
$$

results in:
- Very fast stabilization
- Slight overshoot
- Much larger control effort
    
![](https://lh3.googleusercontent.com/d/1bYv3LHUaMc_5vdATIyB-G6N8oQsgm8bK)

---
### Conclusion: Pole placement limitations

Pole placement allows us to:

- Directly shape system behavior
    
- Control speed, damping, and oscillations
    

However:

- It is not always possible
    
- Eigenvalue choice involves trade-offs
    
- Physical actuator limits must be respected
    

In the next lecture, we will investigate:

> What exactly breaks when pole placement fails?

---
- - -
## C) When State Feedback Is Possible: Controllability (🎦 video  4.3)

> [!todo]- Controllability
> Video: [https://youtu.be/AG0JFq5BwNk](https://youtu.be/AG0JFq5BwNk "Compartir vínculo")
> <iframe width="560" height="315" src="https://www.youtube.com/embed/AG0JFq5BwNk?si=g1IOvSWKclbxypgR" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

**Motivation: Why Pole Placement Sometimes Fails**
In the previous lecture, we saw that something strange was happening:

- Sometimes pole placement works
    
- Sometimes it fails completely
    

The *root of the problem* lies in the **$B$ matrix**.

The $B$ matrix represents the **actuators** of the system.  
If we have weak actuators, or no actuators at all, then:

- We cannot influence the system
    
- No controller can fix that
    

This notion of **control authority** is formalized by the concept of **[[controllability]]**, which is the topic of this lecture.

---
### A Discrete-Time Motivation Example

To build intuition, we start with a **discrete-time system**.

![](https://lh3.googleusercontent.com/d/1nw1T1QDyQipmh6MTzTCJu5PpNpWKrRUA)

Assume:

- The system starts at the origin:  
    $$  
    x_0 = 0  
    $$
    
- The state has dimension $n$
    

The goal is:
> In exactly $n$ steps, drive the system to a desired target state $x^*$.

The question is:
> Does there exist a sequence of inputs $u_0, u_1, \dots, u_{n-1}$ that makes this possible?
> 
> ![](https://lh3.googleusercontent.com/d/1pzXWwRSgSO6jUayd4miABXZaHJQdpa4f)

---
#### State Evolution in Discrete Time

![](https://lh3.googleusercontent.com/d/1nw1T1QDyQipmh6MTzTCJu5PpNpWKrRUA)

At time step 1:  
$$  
x_1 = A x_0 + B u_0 = B u_0  
$$
(remember $x_0 = 0$)

At time step 2:  
$$  
x_2 = A x_1 + B u_1 = A B u_0 + B u_1  
$$

At time step 3:  
$$  
x_3 = A^2 B u_0 + A B u_1 + B u_2  
$$

Continuing this process, after $n$ steps we obtain:  

$$  
x_n =  
A^{n-1} B u_0

- A^{n-2} B u_1
    
- \cdots
    
- B u_{n-1}  
    $$

Notice we can rewrite this in matrix form, 
![](https://lh3.googleusercontent.com/d/1AsyozrWtCnL2mJkimSlpQ6CeXw44FuSs)

So... is the sequence of inputs $u_0, u_1, \dots, u_{n-1}$ able to make the following true? 
$$  
x_n = x^*
$$
where $x^*$ is the desired target state.

In other words, is the system controllable? 

---
#### The Controllability Matrix

Let's find out if the system is controllable. 

we want to solve, 

$$  
x^* = x_n
$$
where. 
- $x^*$ is the desired target state.
- $x_n$ is the process, after $n$ steps.

We can rewrite the above expression compactly as:  

![](https://lh3.googleusercontent.com/d/1jguaJUWy0JtAtFNDB92XyIONFotMxqbC))

where:  
$$  
\Gamma =  
\begin{bmatrix}  
B & AB & A^2B & \cdots & A^{n-1}B  
\end{bmatrix}  
$$

This matrix $\Gamma$ is called the **[[controllability matrix]]**.

Its dimensions are: $n \times (mn)$  
where:
- $n$ = dimension of the state
- $m$ = dimension of the input
    

---
##### Rank Condition for Reachability

The equation:  
$$  
x^* = \Gamma u  
$$

has a solution **if and only if**:  
$$  
\operatorname{rank}(\Gamma) = n  
$$

The rank is the number of **linearly independent columns** of $\Gamma$.

This means:
- $\Gamma$ must span the entire state space
- Otherwise, some directions in the state space cannot be reached
    

> [!abstract]- #LearnMore about the [[Rank of a Linear Transformation]]
> ![](https://lh3.googleusercontent.com/d/1WGUe12yF2jjY5634CjKl6OEhLZjfRGZP)
> <iframe width="560" height="315" src="https://www.youtube.com/embed/uQhTuRlWMxw?si=RYac-jMFCr114YfU" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

---
### Continuous-Time Definition of Controllability

Now consider a continuous-time linear system:  
$$  
\dot{x} = A x + B u  
$$  
with $x \in \mathbb{R}^n$.

The system is said to be **completely controllable** if:

> For any initial state $x_0$ and any final state $x^*$, there exists an input $u(t)$ that drives the system from $x_0$ to $x^*$ in finite time.

---
#### Controllability Theorem (Rank Test)

Define the controllability matrix:  
$$  
\Gamma =  
\begin{bmatrix}  
B & AB & A^2B & \cdots & A^{n-1}B  
\end{bmatrix}  
$$

**Controllability Theorem**: 
A linear time-invariant system is **completely controllable**  
**if and only if**:  
$$  
\operatorname{rank}(\Gamma) = n  
$$

This is known as the **rank test for controllability**.

![](https://lh3.googleusercontent.com/d/1ZLyNNETajaPFhxnhKul3WqpQwZRVud42)

---
### Example: Two Systems Compared

We now compare two systems.

![](https://lh3.googleusercontent.com/d/11CFPasDVNCGVbnZcUbJiQdpyZ_D89I2q)

Both are:

- Two-dimensional ($n = 2$)
    

So in both cases:  
$$  
\Gamma = [B ;; AB]  
$$

---

#### Not Controllable System

For the first system:
- The columns of $\Gamma$ turn out to be linearly dependent
    

![](https://lh3.googleusercontent.com/d/1tLfI_iwqtgjoOfVBRnPl8NDyfmOsR80Z)

In fact:
- The second column is just a scalar multiple of the first
    

This means:  
$$  
\operatorname{rank}(\Gamma) = 1 < 2  
$$

The system is **not completely controllable**.

This is exactly the system for which pole placement failed earlier.

---

#### Controllable System: Point Mass example

For the point mass system:  

![](https://lh3.googleusercontent.com/d/1uUqQSX3EFrmqWe0LypJF762QeflsWvJd)

These columns are linearly independent.

Thus:  
$$  
\operatorname{rank}(\Gamma) = 2  
$$

The system is **completely controllable**.

---
### Controllability and Pole Placement Theorem

We now arrive at the second major theorem.

Consider the state feedback law:  
$$  
u = -Kx  
$$

which yields the closed-loop system:  
$$  
\dot{x} = (A - BK)x  
$$

Then:

> Arbitrary pole placement is possible  
> **if and only if**  
> the system is completely controllable.

This explains exactly why pole placement failed in earlier examples:

- The system lacked controllability
    
- No controller could overcome that limitation
    
![](https://lh3.googleusercontent.com/d/1zteg671qBJapPM4rcQUNFIBX4atWk5Wm)

---
### Computing Controllability in MATLAB

In practice, controllability is easy to check.

![](https://lh3.googleusercontent.com/d/1Hffc5SruBUiwhP1T0R_FI5wWfvmL5ocp)

In MATLAB:

```
G = ctrb(A, B)
rank(G)
```

For the point mass system:

- The rank equals the state dimension
    
- The system is completely controllable
    

This also means:

- We can place the poles arbitrarily
    
- We can drive the system between any two states
    

---
### Important Clarification: Reachability vs Trajectories

Complete controllability means:
> You can go from any initial state to any final state

It does **not** mean:
> You can follow any arbitrary trajectory

#### Point Mass Example (Reachability vs Trajectories)

For the point mass:
- $x_1$ = position
- $x_2$ = velocity
    

Suppose:
- Position is positive
- Velocity is positive
    
You cannot immediately move backward:
- Positive velocity means position must increase
    ![](https://lh3.googleusercontent.com/d/1bLtswZnmmQ_fpdkx2D7_rvovsCG9xYST)

To move backward:
1. First reduce velocity to zero
2. Then make velocity negative
3. Move backward
4. Then accelerate forward again if needed
    ![](https://lh3.googleusercontent.com/d/1tYMbp_cJfZuIEGwxGGYMS5bBvBuCSn0t)

Thus:
- Arbitrary trajectories may be impossible
- Arbitrary state-to-state transfers are still possible
    

---
### Key Takeaway: Controllability test

Controllability answers the fundamental question:

> Do we have enough control authority to influence all directions of the system?

- If **yes** → pole placement is possible
    
- If **no** → no controller can fix the system
    

This makes controllability the **core obstruction** to control design.

---
- - - -
## D) Why Pole Placement Fails: Controllability Limitations (🎦 video 4.4)

> [!todo]- Segway Robots
> Video: https://youtu.be/bJM9jU-P_H0
> <iframe width="560" height="315" src="https://www.youtube.com/embed/bJM9jU-P_H0?si=XrWVjxavdYHwkZiB" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

**Recap: Pole Placement and Controllability**:
In previous lectures, we developed a **general procedure for controller design** using pole placement.

The idea was:
- Choose control gains such that the **closed-loop eigenvalues** match desired eigenvalues
    ![](https://lh3.googleusercontent.com/d/1Y0fbl0xD89h2hBgDd4QeKj9swf_SogAX)
    ![](https://lh3.googleusercontent.com/d/1vFw-3FJosshoqQRfnGhHtves0ano1N3m)

We also learned a critical limitation:
- Pole placement is possible **if and only if** the system is **completely controllable**
    ![](https://lh3.googleusercontent.com/d/1ZLyNNETajaPFhxnhKul3WqpQwZRVud42)
    ![](https://lh3.googleusercontent.com/d/1zteg671qBJapPM4rcQUNFIBX4atWk5Wm)

If a system is not completely controllable:
- Pole placement fails
- More generally, we cannot make the system behave arbitrarily
- The only real fix is to change the actuators, meaning a different $B$ matrix
    

---
### Goal of This Lecture (Control a Segway-style robot)

In this lecture, we apply these ideas to a **much more complex robotic system**:
> A Segway-style robot

![](https://lh3.googleusercontent.com/d/1CMrQImaW_I-iqpQdeTEN8nTMylanbXBS)

This is a robot that:
- Balances on two wheels
- Behaves roughly like a **unicycle**
- Has an **inverted pendulum** mounted on top
    
At Georgia Tech, this system is known as the **Golem Krang** robot.
![](https://lh3.googleusercontent.com/d/1OgFu61pLG4eTJlTps3O009DLWxTT5YJk)

---
### Step1) High-Level Modeling of the Segway Robot

Conceptually, the Segway consists of:

1. A unicycle base
	![](https://lh3.googleusercontent.com/d/1HxVIuFzIOp2VKYojhTWDgxCNVCdaT0ZK)
    
2. An inverted pendulum on top
    ![](https://lh3.googleusercontent.com/d/1sFA86UzBi2o8289H_oqlZOc1-cxojiKx)

We already know how to model:
- Unicycles 
	![](https://i.imgur.com/5LSAeQG.png)
	![](https://i.imgur.com/DupCUFq.png)
	
- Inverted pendulums
    ![](https://i.imgur.com/LAVp559.png)

*Rememeber*:
- [[Module 2 - Introduction to Mobile Robotics and Wheeled Robot Models]]
- [[Module 3 - Introduction to Linear State-Space Control Theory]]

There are additional dynamics involved, but these form the core structure.

---
#### Unicycle Base Dynamics

Let:
- $x_1, x_2$ be the $x$ and $y$ position of the base
- $\psi$ be the heading angle
- $v$ be the translational velocity
- $\omega$ be the angular velocity
    
![](https://lh3.googleusercontent.com/d/1w3SnfbzRYo7KUp-mTK5diYw-ivgEgBMt)

The unicycle kinematics are:  
$$  
\dot{x}_1 = v \cos \psi  
$$  
$$  
\dot{x}_2 = v \sin \psi  
$$  
$$  
\dot{\psi} = \omega  
$$

---
#### Inverted Pendulum Dynamics

For the inverted pendulum:
- $\phi$ is the tilt angle away from upright
- $\dot{\phi}$ is the angular velocity of the pendulum
    

These variables describe how the Segway balances.

![](https://lh3.googleusercontent.com/d/1KyljhnoZ6YiWE0rb3NM0S1P_7L1D0l2h)

---
#### Inputs and Extended State Space

The actual inputs to the Segway are:
- Left wheel torque
- Right wheel torque
    ![](https://lh3.googleusercontent.com/d/11qUYyY2qa9F--_roDL3QDYEPslOqNDfh)

Torques generate:
- Forces
- Accelerations
    

Because of this, we must include:
- $\dot{v}$ and $\dot{\omega}$
    

This means:
- $v$ and $\omega$ are treated as **states**, not inputs
    

The full state now includes:
- Position and orientation of the base
- Translational velocity
- Angular velocity
- Pendulum angle $\phi$
- Pendulum angular velocity $\dot{\phi}$
    ![](https://lh3.googleusercontent.com/d/1OlrkhJ4okTp27BoNFfBq5DSsjTYqCrDg)

the input remains as: 
- Left wheel torque
- Right wheel torque
	![](https://lh3.googleusercontent.com/d/1kckXfvUmRufB8GCJRX4eXPFY57x7RPv3)

---
### Step2) Full Nonlinear Model

Writing down the full dynamics, 

from the state, 
![](https://lh3.googleusercontent.com/d/1OlrkhJ4okTp27BoNFfBq5DSsjTYqCrDg)

to its derivative,
![](https://lh3.googleusercontent.com/d/1gE2VsKveaK3n-tnmebwKBdNMscDmZYJL)

this leads to:
- A very complicated nonlinear system
    ![](https://lh3.googleusercontent.com/d/1drp0fqH66TzHHYL5fCSDrOXzj-pVP3rw)

Rather than working directly with this, the next step is standard.

---
#### Linearization

The system is linearized around:
- Zero wheel torques
- Zero position
- Heading aligned with the $x$ axis
- Pendulum perfectly upright
    ![](https://lh3.googleusercontent.com/d/1Z5e2f44QsNgJ7mT1p6vAy8FeYAn6Xmxu)

This operating point corresponds to:  
$$  
x = 0,\quad u = 0  
$$

After linearization, the system takes the form:  
$$  
\dot{x} = A x + B u  
$$

The exact matrices $A$ and $B$ are shown,

![](https://lh3.googleusercontent.com/d/1Tckr5P-YyxATHnitNpthvGAKx5UUxCGP)

---

### Step3) Checking Controllability of the Full System

Before attempting pole placement, we must check **controllability**.

Using MATLAB:
- The rank of the controllability matrix is computed
    ![](https://lh3.googleusercontent.com/d/1ThZnPQOWzyZMoh5q9uZs8uURl-zPLrKR)

Result:
- Rank = 6
    

However:
- The system dimension $n = 7$
    ![](https://lh3.googleusercontent.com/d/1OlrkhJ4okTp27BoNFfBq5DSsjTYqCrDg)

Since:  
$$  
\operatorname{rank}(\Gamma) \neq n  
$$

the full linearized Segway system is **not completely controllable**.

---
#### Why Controllability Fails

The issue comes from the **unicycle base**.

$$
  \begin{bmatrix} \delta\dot{x} \\ \delta\dot{y} \\ \delta\dot{\phi} \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \\ 0 \end{bmatrix} + \begin{bmatrix} \delta{v} \\ 0 \\ \delta{\omega} \end{bmatrix}$$

From earlier lectures (in [[Module 3 - Introduction to Linear State-Space Control Theory]]):

- Linearized unicycle dynamics cannot move sideways
	![](https://i.imgur.com/Qzqud0Z.png)

- Specifically, motion in the $y$ direction is lost after linearization
    ![](https://i.imgur.com/gVJeuaq.png)

This lack of sideways control reduces controllability.

---
### A new attempt: Reducing the State Space

To fix this, we simplify the problem.

Instead of controlling:
- Absolute position and orientation of the base
    ![](https://lh3.googleusercontent.com/d/1EjK0Fjp6WtRKOp0No4z0FLNCAsttuwAO)

We focus on controlling:
- Translational velocity $v$
- Angular velocity $\omega$
- Pendulum angle $\phi$
- Pendulum angular velocity $\dot{\phi}$
    ![](https://lh3.googleusercontent.com/d/1y6MruffbNY0nWsL0rPrRagJtwP_SukZ1)

We remove:
- $x_1$
- $x_2$
- $\psi$
    

This yields a **4-state system**.

![](https://lh3.googleusercontent.com/d/1XDCV1hWA4MnUHbYPNj1bMlY3l0sQsL55)

---
#### Step3) Controllability of the Reduced System

For the reduced system:
- State dimension $n = 4$
    ![](https://lh3.googleusercontent.com/d/1y6MruffbNY0nWsL0rPrRagJtwP_SukZ1)

Computing the controllability matrix gives:  
$$  
\operatorname{rank}(\Gamma) = 4  
$$
![](https://lh3.googleusercontent.com/d/1R9ahvzJ85yxxhNoPEGB8c-IPF9oJcT-I)

This reduced system is **completely controllable**.

Now pole placement is possible.

---
#### Step4) Stabilizing Around Desired Velocities

Instead of stabilizing to:  
$$  
v = 0,\quad \omega = 0  
$$

we want the Segway to move.

Define:
- Desired translational velocity $v_d$
- Desired angular velocity $\omega_d$

We want:
- $\phi = 0$
- $\dot{\phi} = 0$
    
meaning the pendulum remains upright.

---
##### Change of Variables

![](https://lh3.googleusercontent.com/d/1f3nigKZZJGylTQWoNoFrpPHK3Lj8mfsM)

Define a shifted state:  
$$  
\tilde{x} = x - \Delta  
$$

where:  
$$  
\Delta =  
\begin{bmatrix}  
v_d \  
\omega_d \  
0 \  
0  
\end{bmatrix}  
$$

Since $\Delta$ is constant, the derivative becomes:  
$$  
\dot{\tilde{x}} = \dot{x}  
$$
![](https://lh3.googleusercontent.com/d/1CbR8kV2-sdQTVpvX-EtNr5EmvQmqnEoC)

Luckily, because of the structure of $A$:  
$$  
A\Delta = 0  
$$

This leads to:  
$$  
\dot{\tilde{x}} = A\tilde{x} + Bu  
$$

The system dynamics remain unchanged in form.

We can use, 
![](https://lh3.googleusercontent.com/d/1-jP8diL3oKGDg-QS64LtH8xOquzkNZM7)

with the same A and B matrices we got before, 

![](https://lh3.googleusercontent.com/d/1XDCV1hWA4MnUHbYPNj1bMlY3l0sQsL55)

---
#### Step5) Pole Placement for the Segway

We now design:  
$$  
u = -K\tilde{x}  
$$

Pole placement is used to select eigenvalues.

Design choices:
- No imaginary parts (to avoid oscillations)
- Real negative eigenvalues
    

Example eigenvalues:  
![](https://lh3.googleusercontent.com/d/1Qp7GyVTphX6MY9eh3pB6J4l6uLlKqSe7)

The smallest eigenvalue determines the overall response speed.

The gain matrix $K$ is computed using MATLAB:

```
K = place(A, B, P)
```

---
### Interpretation of the Control Strategy

By controlling:
- $v$ and $\omega$
    ![](https://i.imgur.com/DupCUFq.png)

we are effectively controlling:

- The **curvature** of the path
    

Since:  
$$  
\text{curvature} = \frac{\omega}{v}  
$$

Changing $v_d$ and $\omega_d$ allows us to steer the robot.

![](https://lh3.googleusercontent.com/d/1Zfgyb68q7tT3HBuxNbwaItTyTn4C8O4h)

- - -
#### What is curvature, intuitively?

![](https://lh3.googleusercontent.com/d/1JC59bcGFWvFH6RaUycPlK_D9J7P9yfCL)

**Curvature answers one question:**

> *How sharply am I turning right now?*

* Straight line → curvature = 0
* Gentle turn → small curvature
* Tight turn → large curvature

Geometrically:
* Curvature = **how fast the direction of motion is changing**
* More precisely: **change in heading per unit distance traveled**

By definition:
$$
\omega = \frac{d\theta}{dt}
$$

And distance traveled:
$$
ds = v , dt
$$

So the **change in heading per distance** is:
$$
\frac{d\theta}{ds}
$$

This quantity **is curvature**.

$$
\text{curvature} = \frac{d\theta}{ds}
$$
---
### Simulation Results

A simulation of the Segway robot is shown.

![](https://lh3.googleusercontent.com/d/1qzF4JVwY5McKDuO9mmPZtn1XwsPBXMuy)

Observations:
- Translational velocity converges quickly to its reference
- Angular velocity converges more slowly
- The pendulum remains upright
    

Importantly:
- The simulation uses the **full nonlinear model**
- The controller was designed using a linearization
    

---
#### Validity of the Linearization

The linear controller works well:
- For moderate reference commands
    

However:
- Very large step inputs cause failure
- The robot can tip over
    ![](https://lh3.googleusercontent.com/d/1mC9WtQIN4_vCOMjFuxHTLPcwviVHx_55)

This shows:
- Linearization is valid locally
- Extreme commands exceed its validity range
    

---
### Key Takeaways: Segway robot

- Controllability determines whether pole placement is possible
    
- Large robotic systems may need **state reduction**
    
- Linear controllers can stabilize nonlinear systems locally
    
- Reference tracking can be achieved via state shifting
    

---
- - - 
## E) Estimating the State from Outputs: Luenberger Observers (🎦 video 4.5)

> [!todo]- Observers
> Video: [https://youtu.be/vQLgXRrqoI8](https://youtu.be/vQLgXRrqoI8 "Compartir vínculo")
> <iframe width="560" height="315" src="https://www.youtube.com/embed/vQLgXRrqoI8?si=rr1hbOqN-XNewEHT" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

**Motivation: The Missing State Problem**

Up to this point, we have essentially declared success in **controller design**:

- We use [[pole placement]]
    
- We check [[controllability]]
    
- We compute a gain $K$
    
- We implement $u = -Kx$
    

However, there is a major practical problem.

We **do not have access to $x$**.
What we actually measure is: $y$
![](https://lh3.googleusercontent.com/d/18aADBETiRi7gBi091FDqhlDJBdamgVqo)

So the real problem is:
> How do we compute a control input $u$ if we do not know the state $x$?

---
### The Core Idea: Estimating the State

Since we do not have $x$, the idea is to **estimate it**.

Conceptually:
- We measure $y$
- We pass $y$ through a “magic block”
- Out of that block comes an estimate of the state
    ![](https://lh3.googleusercontent.com/d/1eB02_k4THxjEfupQ4VNYDpmoXfeLXoue)

This estimate is denoted:  
$$  
\hat{x}  
$$

The block that produces $\hat{x}$ from $y$ is called an **[[observer]]**.

---
### What an Observer Does (Predict + Correct)

An observer:
- Takes sensor measurements $y$
- Uses a model of the system
- Produces an estimate $\hat{x}$ of the true state $x$
    

We should not expect:  
$$  
\hat{x} = x  
$$  
exactly.

But we would like:  
$$  
\hat{x} \to x  
$$  
as time progresses.

---
#### Predictor–Corrector Structure

Observer design follows a **predictor–corrector** structure.

Consider the system (ignoring inputs for now):  
$$  
\dot{x} = Ax  
$$  
$$  
y = Cx  
$$

---
##### Predictor (copy of the system dynamics)

We first make a copy of the system dynamics:  
$$  
\dot{\hat{x}} = A\hat{x}  
$$

This part is called the **[[predictor]]**.  
It predicts how the state estimate evolves based on the model.

However, prediction alone is not enough.

---
##### Corrector (compare predictor to sensor data)

We compare:
- The actual output: $y$
- The predicted output: $C\hat{x}$
    
The difference:  
$$  
y - C\hat{x}  
$$  
tells us how wrong the estimate is.

We feed this difference back into the estimator using a gain matrix $L$:  
$$  
\dot{\hat{x}} = A\hat{x} + L(y - C\hat{x})  
$$

- The first term is the [[predictor]]
- The second term is the [[corrector]]
    
This structure is known as a **[[Luenberger observer]]**, named after David Luenberger.

---
### Step1) Estimation Error Dynamics

Define the estimation error:  
$$  
e = x - \hat{x}  
$$

We do not know $e$ (since we do not know $x$),  
but we can still derive its dynamics.

---
#### Deriving the Error Equation

We compute the dynamics:  
$$  
\dot{e} = \dot{x} - \dot{\hat{x}}  
$$

Substitute:
- $\dot{x} = Ax$
- $\dot{\hat{x}} = A\hat{x} + L(y - C\hat{x})$
    

![](https://lh3.googleusercontent.com/d/1HPx_hqLiIxtGQvRhzglqQPEjJTFF6abr)

Using $y = Cx$, we obtain:  
$$  
\dot{e} = (A - LC)e  
$$

This equation completely describes how the estimation error evolves.

---
### Step2) Observer Design Objective

The goal is simple:
> Make the estimation error go to zero.

This means we want:  
$$  
e(t) \to 0  
$$

Which requires the matrix:  
$$  
A - LC  
$$  
to be **asymptotically stable**.

In other words:
- All eigenvalues of $(A - LC)$ must have negative real parts
    

---
#### Designing the Observer Gain Using Pole Placement

At this point, observer design looks **exactly like control design**.

![](https://lh3.googleusercontent.com/d/1Yn1VXCdje2vkUqZLzJcNVjewcClyVoWq)

- In control design, we place poles of $(A - BK)$
    
- In observer design, we place poles of $(A - LC)$
    

So we use **pole placement** again.

---
### Example: Observer Design for a 2-State System

Consider:  
$$  
\dot{x} = Ax  
$$  
$$  
y = Cx  
$$

![](https://lh3.googleusercontent.com/d/15rxbr-3zIgNXIlHOVPuvw95jvIy2fxGV)

In this example:
- $C$ is $1 \times 2$
- Therefore, $L$ must be $2 \times 1$
    

This ensures that $LC$ is a $2 \times 2$ matrix.

---

#### Error Dynamics Matrix

We form:  
$$  
A - LC  
$$

This yields a specific $2 \times 2$ matrix whose eigenvalues determine the behavior of the estimation error.

![](https://lh3.googleusercontent.com/d/14EfhmtkgUIR0A2s6WBK3DwTNqDnMgMiH)

---
#### Choosing Desired Eigenvalues

As usual, we choose our favorite eigenvalues.

For simplicity:  
$$  
\lambda_1 = -1,\quad \lambda_2 = -1  
$$

The desired characteristic polynomial is:  
$$  
(\lambda + 1)^2  
$$

---
#### Matching Coefficients

We compute:  
$$  
\det(\lambda I - (A - LC))  
$$
![](https://lh3.googleusercontent.com/d/1gkdx47zhzJyEnsJjQm9xBGfbZ8lv-SJY)

Then:
- Match coefficients with the desired polynomial
- Solve for the components of $L$
    

The resulting observer gain is:  
$$  
L =  
\begin{bmatrix}  
-\frac{2}{3} \  
\frac{1}{3}  
\end{bmatrix}^T  
$$

---

### Observer Dynamics with the Designed Gain

The observer equation becomes:  
$$  
\dot{\hat{x}} = A\hat{x} + L(y - C\hat{x})  
$$

![](https://lh3.googleusercontent.com/d/1E1Jm3f2onh3AxW6Qg5iZHCiUyqrrNRUB)

Simulation results show:
- $\hat{x}_1 \to x_1$
- $\hat{x}_2 \to x_2$
    ![](https://lh3.googleusercontent.com/d/18WkTdcJNvzgq6Rt5VMtkOIRBGx0iSC-F)

The estimated state converges to the true state over time.

---
#### Interpreting the Observer

![](https://lh3.googleusercontent.com/d/1ZK__G8Zv5n_x2GgxwBJ98gS0LiU_UvXt)

What is happening conceptually:

- The system produces measurements $y$
    
- The observer:
    
    - Predicts the state using the model
        
    - Corrects the prediction using measurement error
        
- The output of the observer is $\hat{x}$
    

This gives us a **reconstructed state** that can be used in feedback control.

---
#### Does Observer Design Always Work?

No.

Just like pole placement in control design:

- Observer pole placement does **not always work**
    

The limitation here is **not controllability**, but something closely related.

---
##### Preview: Observability

For observer design, the relevant concept is **[[observability]]**.

Observability answers the question:
> Do the sensors provide enough information to reconstruct the state?

If the system is not observable:

- No observer can recover $x$ from $y$
    

The next lecture is devoted entirely to:
> **Observability**

---
### Key Takeaway: Observer Design and Observability

- Controllers require the state $x$
    
- Observers reconstruct $x$ from measurements $y$
    
- Observer design uses pole placement on $(A - LC)$
    
- Observer success depends on **observability**, not controllability
    

---
- - -
## F) When State Estimation Is Possible: Observability (🎦 video 4.6)

> [!todo]- Observability
> Video: [https://youtu.be/qG9L_xbNJhs](https://youtu.be/qG9L_xbNJhs "Compartir vínculo")
> <iframe width="560" height="315" src="https://www.youtube.com/embed/qG9L_xbNJhs?si=FjimVzgJ7ptlIcHF" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

**Motivation: Why Observability Matters**

In the previous lecture, we introduced **observers** as a way to estimate the state.
![](https://lh3.googleusercontent.com/d/1Wfb50UNyjLgbyqTeMdI10wC9QFKZP9MA)

The structure was:
- A predictor that copies the system dynamics
- A corrector that uses output error
- An observer gain $L$ designed using pole placement
    

This allowed us to construct:  
$$  
\hat{x} \approx x  
$$

However, just like **control design**, observer design does **not always work**.

The missing concept is **[[observability]]**.

---
### Reminder: Observer Error Dynamics

The observer has the form:  
$$  
\dot{\hat{x}} = A\hat{x} + L(y - C\hat{x})  
$$

Define the estimation error:  
$$  
e = x - \hat{x}  
$$

Its dynamics are:  
$$  
\dot{e} = (A - LC)e  
$$

We want to choose $L$ so that:

- All eigenvalues of $(A - LC)$ have negative real parts
    
- The estimation error converges to zero
    

But this is only possible if the system is **observable**.

---
### Intuition for Observability

Observability answers the question:
> Can we reconstruct the internal state of the system using output measurements?

In other words:

- We do not see $x$
    
- We only see $y$
    
- Is $y$ rich enough to infer $x$?
    

---
### Discrete-Time Intuition for Observability

To build intuition, consider a discrete-time system:  
$$  
x_{k+1} = Ax_k  
$$  
$$  
y_k = Cx_k  
$$

We start from an unknown initial state $x_0$.

The question is:
> By collecting enough outputs, can we recover $x_0$?

---
#### Outputs Over Time

At time $k = 0$:  
$$  
y_0 = Cx_0  
$$

At time $k = 1$:  
$$  
y_1 = Cx_1 = CAx_0  
$$

At time $k = 2$:  
$$  
y_2 = CA^2x_0  
$$

And so on.

At time $k = n-1$:  
$$  
y_{n-1} = CA^{n-1}x_0  
$$

---
### The Observability Matrix

Stacking these outputs together gives:  

![](https://lh3.googleusercontent.com/d/192qyD6m1JQ8GMG4lLKCpCpQexq3GwuL4)

This matrix is called the **[[observability matrix]]**:  
$$  
\Omega =  
\begin{bmatrix}  
C \\  
CA \\  
\vdots \\  
CA^{n-1}  
\end{bmatrix}  
$$

This is the observer-side counterpart of the [[controllability matrix]].

---
#### Recovering the Initial State

We can recover $x_0$ from measurements if and only if:  
$$  
\Omega \text{ has full rank}  
$$

That is:  
$$  
\text{rank}(\Omega) = n  
$$

This means the rows (or columns) of $\Omega$ are linearly independent.

---
### Continuous-Time Observability

The same idea applies to continuous-time systems:  
$$  
\dot{x} = Ax  
$$  
$$  
y = Cx  
$$

The definition carries over directly.

---

### Definition: Complete Observability

A system is **completely observable** (CO) if:
> The initial state can be uniquely determined from the output measurements.

---
#### Observability Theorem 1 (Rank Test)

The system:  
$$  
\dot{x} = Ax,\quad y = Cx  
$$

is completely observable **if and only if**:  
$$  
\text{rank}(\Omega) = n  
$$

where:  
$$  
\Omega =  
\begin{bmatrix}  
C \\  
CA \\  
\vdots \\  
CA^{n-1}  
\end{bmatrix}  
$$

This is the **observability rank condition**.

![](https://lh3.googleusercontent.com/d/18tsEAxKq6oM8USAWNkddVKQr-k6tSqgU)

---
### Observability and Observer Design

Now we connect observability to observer design.

Recall the error dynamics:  
$$  
\dot{e} = (A - LC)e  
$$

We want to place the eigenvalues of $(A - LC)$ arbitrarily using pole placement.

---
#### Observability Theorem 2 (Dual to Controllability)

Pole placement for observer design is possible **if and only if**:
> The system is completely observable.

![](https://lh3.googleusercontent.com/d/1onVMmtdNtlck1CNWXW4ICw7J4bgFrm8p)

This is the exact dual of controllability:

|Control Design|Observer Design|
|---|---|
|Stabilize $x$|Stabilize $e$|
|Uses $B$|Uses $C$|
|Controllability required|Observability required|
|Place poles of $A - BK$|Place poles of $A - LC$|
Key Insight: Duality (control design and observer design)

Observer design is mathematically equivalent to control design:

- Control design stabilizes the **state**
    
- Observer design stabilizes the **estimation error**
    

Everything mirrors perfectly.

**Big Picture Takeaway**:
- Controllability tells us if we can move the system
    
- Observability tells us if we can see the system
    
- Observers reconstruct the state
    
- Controllers use the reconstructed state
    
- Together, they allow full control using only outputs

---
### What Comes Next

We are now extremely close to solving the original problem:

- Controllers require $x$
    
- We only measure $y$
    
- Observers allow us to estimate $x$ from $y$
    
- Observability tells us when this is possible
    

The final step is to **combine**:

- State feedback control
    
- State estimation via observers
    

This leads to:
> Output-feedback control for linear systems

That is the topic of the next lecture.

---
- - -
## G) Combining State Feedback and Observers: The Separation Principle (🎦 video 4.7)

> [!todo]- The Separation Principle
> Video: [https://youtu.be/TLeeRNUQEFY](https://youtu.be/TLeeRNUQEFY "Compartir vínculo")
> <iframe width="560" height="315" src="https://www.youtube.com/embed/TLeeRNUQEFY?si=cJR2p1MxpW_cPLjp" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

**Big Picture: Putting Everything Together**

Up to now, we have built several powerful tools:

- **Controllability**  
    Tells us whether we can control the system if the state is available.
    
- **State feedback control**  
    Lets us stabilize the system using $u = -Kx$.
    
- **Observability**  
    Tells us whether we can recover the state from outputs.
    
- **Observers**  
    Allow us to estimate the state $\hat{x}$ from measurements $y$.
    
- **Pole placement**  
    Lets us assign eigenvalues wherever we want.
    

The missing piece is **how all of this fits together**.

That answer is the **separation principle**.

---
### The Core Problem

We start with a standard linear system:  
$$  
\dot{x} = Ax + Bu  
$$  
$$  
y = Cx  
$$

What we want:
- Stabilize the system
- Use state feedback
    

What we actually have:
- No access to $x$
- Only access to $y$
    

**Key Assumption**
![](https://lh3.googleusercontent.com/d/1s2MnUy1dZYxyoZHbzm7uvDhezFCh9JLG)

From here on, we assume:
- The system is **completely controllable**
- The system is **completely observable**
    

If this is not true, then:
- We need better actuators (change $B$)
- Or better sensors (change $C$)
    

Without both properties, control is fundamentally impossible.

---
#### Step 1: Design the Controller (Pretend We Have the State)

We **ignore reality for a moment** and pretend that $x$ is available.

We design:  
$$  
u = -Kx  
$$

This gives the closed-loop dynamics:  
$$  
\dot{x} = (A - BK)x  
$$

Using pole placement, we choose $K$ so that:
- All eigenvalues of $(A - BK)$ have negative real parts
    

At this stage, everything is theoretically perfect.

---
##### Reality Check: We Do Not Have $x$

In reality, we implement:  
$$  
u = -K\hat{x}  
$$

So the controller uses the **estimated state**, not the true state.

This means control design and implementation are **not the same thing**.

---
#### Step 2: Design the Observer

To obtain $\hat{x}$, we build an observer:  
$$  
\dot{\hat{x}} = A\hat{x} + Bu + L(y - C\hat{x})  
$$

Key points:

- The predictor copies the plant dynamics ($A\hat{x} + Bu$)
    
- The corrector uses output error ($y - C\hat{x}$)
    
- The observer **must receive both $y$ and $u$**
    

Define estimation error:  
$$  
e = x - \hat{x}  
$$

Its dynamics are:  
$$  
\dot{e} = (A - LC)e  
$$

We choose $L$ via pole placement so that:
- The estimation error converges to zero
    

---
### The Big Question: Does This Combined System Work?

We want **both**:
- $x \to 0$ (system stabilizes)
- $e \to 0$ (state estimate becomes accurate)
    

To check this, we must analyze the **joint dynamics**.

#### Joint System Dynamics

Using:  
$$  
x = \hat{x} + e  
$$
![](https://lh3.googleusercontent.com/d/1L0rm4h2FJg-w11gZ4L7oRyKOe_1XkBPD)

We can write the combined dynamics as:  

![](https://lh3.googleusercontent.com/d/1LsouNR1tyy9SK_EDEX3D7YRq5xQUjmsj)

This is a **block upper-triangular matrix**.

---
#### Crucial Property of Block Triangular Matrices

![](https://lh3.googleusercontent.com/d/1TfuBMS7j_73KSrxT3IV0ZwK-NEQrFqYL)

For block triangular matrices:
- The eigenvalues of the full matrix are simply the eigenvalues of the diagonal blocks
    

That means the eigenvalues are:
- Eigenvalues of $(A - BK)$
- Eigenvalues of $(A - LC)$
    

There is **no coupling between the two designs** in terms of stability.

![](https://lh3.googleusercontent.com/d/1PPnOSPuiQp2t7CvNgA6IxJFRSSXkBV45)

> [!abstract]- #LearnMore about [[Eigenvalues of a Triangular Matrix]]
><iframe width="560" height="315" src="https://www.youtube.com/embed/MUn89pXFj2Q?si=ZSKuKgZxi2ePd1Dh" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

---
### The Separation Principle (the combined system)

This leads to the central result:

 Separation Principle

If:
- The system is completely controllable
- The system is completely observable
    ![](https://lh3.googleusercontent.com/d/1XnQUjmyjeVOAWsFRXF-EwJjwBtqGjAr1)

Then:
- Control design and observer design can be carried out **independently**
- The combined system is stable if **both designs are stable**
    

---
#### What This Means Practically

- Control engineers design $K$ **as if the state were known**
    
- Estimation engineers design $L$ **independently**
    
- The two designs do not interfere with each other
    

This is **not approximate**.  
It is an exact mathematical result for linear systems.

---
### Final Controller Structure

The final controller consists of two software blocks:

1. **Observer**  
    $$  
    \dot{\hat{x}} = A\hat{x} + Bu + L(y - C\hat{x})  
    $$
    
2. **State feedback**  
    $$  
    u = -K\hat{x}  
    $$
    

Together, these blocks form the controller.

![](https://lh3.googleusercontent.com/d/1UiDZEbelSvb4b1p8EGws7V5Oabo-xHb-)

The plant (physics) remains unchanged.

**Block Diagram Interpretation**:

- The **plant** outputs $y$
    
- $y$ and $u$ feed into the **observer**
    
- The observer produces $\hat{x}$
    
- $\hat{x}$ feeds into the **state feedback controller**
    
- The controller produces $u$
    

Everything inside the controller happens in software.

---
### Important Note on Transients

The term involving $BK,e$ affects **transient behavior**:

- During startup, estimation errors may influence control
    
- As $e \to 0$, this effect disappears
    

Long-term behavior is fully determined by pole placement.

---
### Why This Is Powerful

The separation principle is the reason modern control works:

- We can control systems without measuring the full state
    
- We can design observers and controllers independently
    
- Complexity scales cleanly
    

Without it, modern robotics and control would be nearly impossible.

---
### Final Takeaway

- Controllability → Can we control?
    
- Observability → Can we see?
    
- Observers → Estimate state
    
- Controllers → Use estimated state
    
- Separation principle → Everything works together cleanly
    

---
- - -
## H) Practical Considerations: Observer Speed, Saturation, and Real-World Control Limitations (🎦 video 4.8)

> [!todo]- Practical Considerations
> Video: https://youtu.be/kpWGdbACL1M
> <iframe width="560" height="315" src="https://www.youtube.com/embed/kpWGdbACL1M?si=Td-JybV9SvO7qMxb" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

### From Theory to Reality (Why “In Theory” Is Not Enough)

In the previous lecture, we reached an important theoretical milestone:  
using the **Separation Principle**, we can design

- a **state-feedback controller** (using pole placement, LQR, etc.)
    
- an **observer** (to estimate the state)
    

**independently**, and everything works — **in theory**.

![](https://lh3.googleusercontent.com/d/1tmrLNV4aBW0SJuCWadjpqSB05ddtxArR)

But now comes the uncomfortable truth:
> _“In theory, theory and practice are the same.  
> In practice, they are not.”_ — attributed to Yogi Berra

This lecture is about **what can go wrong in practice**, and how engineers deal with it.

---
### 1. Controller vs Observer: Who Needs to Be Faster?

A key practical insight:
> **The controller is only useful once the observer has converged.**

Why?
- The controller uses **$\hat{x}$**, not the real $x$
- Early on, $\hat{x}$ may be very wrong
- Bad estimates → bad control actions
    

#### Practical rule of thumb

- **Observer dynamics should be faster than controller dynamics**

- Meaning:
    - Observer poles → **more negative**
    - Controller poles → **slower (but stable)**
        

Why this works:
- The observer “catches up” quickly
- The controller then operates using accurate state estimates
    

---
### 2. Why Fast Observers Are Safe (But Fast Controllers Aren’t)

#### Fast controller poles → problems

- Large gains
    
- Large control signals
    
- Actuator saturation
    
- Hardware stress or instability
    

#### Fast observer poles → mostly fine

- Observer runs **entirely in software**
    
- No actuators involved
    
- No saturation risk
    

**Conclusion:**
> Make observers aggressive.  
> Keep controllers reasonable.

![](https://lh3.googleusercontent.com/d/1SYWkt8oxj-bVC4FtowCK5p-qoO1TsxJ-)

---
### 3. Example: Joint Control on a Humanoid Robot

The lecture demonstrates these ideas on the **Aldebaran humanoid robot**, 

![](https://lh3.googleusercontent.com/d/1LZniJc7QMK5SD6OD72lkfg1OWHs-7hhN)

controlling joint angles.

![](https://lh3.googleusercontent.com/d/14TkX2SH0C7BxXCgxYphqDusiOPnrsgTJ)

#### Physical joint model

Each joint obeys:
- Torque proportional to motor current
- Damping due to friction
    
![](https://lh3.googleusercontent.com/d/1vih2pJ-knDPlVBzlNE5jHwHvqw1101Xr)

Key parameters:
- $J$ — moment of inertia
    
- $K$ — torque constant
    
- $b$ — viscous friction
    
- $i$ — motor current (control input $u$)
    

---
### 4. State-Space Model of a Joint

Define the state:
- $x_1 = \theta$ (angle)
- $x_2 = \dot{\theta}$ (angular velocity)
    
Measurements:
- Only **angle** is measured
- Velocity must be **estimated** <----
    

This gives an LTI system

![](https://lh3.googleusercontent.com/d/1MNX8ULM0TMsxl4JochOt8EM7RRRwP_lS)

we can do the rank test and figure out that the system is:
- **Completely controllable**
- **Completely observable**
    

→ all tools from the course apply.

---
### 5. Tracking a Desired Angle (Not Just Stabilizing to Zero)

In practice, we don’t want:
- $\theta = 0$
    

We want:
- $\theta = \theta_{desired}$
    
#### Define a new error state (similar to our Segway example)

- $e = \theta - \theta_{desired}$
- $\dot{e} = \dot{\theta}$
    
![](https://lh3.googleusercontent.com/d/10bWK6qoCxNJQy-dcFW5yAkYHxSyjygUM)

just like the Segway robot example, let's analyze the dynamics when tracking, 

![](https://lh3.googleusercontent.com/d/1abiCn34AOd9L8kfzABPhHz2mJoifB5yn)
![](https://lh3.googleusercontent.com/d/1_aLDlHzsiKh3XOzMvExwFQ74aKXyBctk)

Key insight:
> The **error dynamics have the same structure** as the original system.

That means:

- Same controller design
    
- Same observer design
    
- Just applied to the **error state**
    
![](https://lh3.googleusercontent.com/d/1xc2DphXvcZXlYMG0AHM1iKc8XMfuSEe5)

---

### 6. Full Observer-Based Control Structure

The final controller consists of **two software blocks**:

#### 1️⃣ Observer

![](https://lh3.googleusercontent.com/d/1rdR2XqflFBFHIBwTrrWZrSe7JPKJZ10x)

- Predicts state using the model
    
- Corrects using output error
    
- Produces $\hat{e}$
    

#### 2️⃣ State feedback controller

![](https://lh3.googleusercontent.com/d/1SRT9L4Vot_TLppElpau1XcY5NfunRN6t)

- Uses $\hat{e}$
    
- Computes control input $u$
    

Meanwhile, the **plant (robot)** is just physics — unchanged.

---
### 7. Real Robot Results

Using this structure:

- Each joint has its own observer + controller
    
- Different desired angles are sent over time
    
- The robot moves smoothly (e.g., waving)
    

![](https://lh3.googleusercontent.com/d/1oy_xuGaguXD3eBBXMVdsI6dW7yDMYy0u)


This demonstrates:

- State estimation
    
- Feedback control
    
- Separation principle
    
- All working together in real hardware
    

---
### 8. Beyond Pole Placement: Other Design Methods

Pole placement is **not the only way** to choose gains.

> Same structure, different way to compute $K$ and $L$

#### Alternative for controller design: LQR

- [[LQR control]]: Minimize a cost:
    
    - State error penalty
        
    - Control effort penalty
        
- Gains come from solving an algebraic Riccati equation
    
- More systematic than pole placement
    

![](https://lh3.googleusercontent.com/d/1rgYVm6e0By2L1oo1IexJzRigtZjYHXG_)


> [!abstract]- #LearnMore about the [[Linear Quadratic Regulator (LQR)]]
> <iframe width="560" height="315" src="https://www.youtube.com/embed/E_RDCFOlJx4?si=uqcEE6m6qVHc9RkG" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
> <iframe width="560" height="315" src="https://www.youtube.com/embed/ZktL3YjTbB4?si=iGgcA7WfHB7sGCCC" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
> <iframe width="560" height="315" src="https://www.youtube.com/embed/wEevt2a4SKI?si=AbqHpv4dFWcMqu4-" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

#### Alternative for observer design: Kalman Filter

- [[Kalman Filter]] accounts for:
    
    - Process noise
        
    - Measurement noise
        
- Minimizes estimation variance
    
- Optimal under Gaussian noise assumptions
    

![](https://lh3.googleusercontent.com/d/143_hNmT4wyOnD5qIZvFHA24eTokaj7Ao)

> [!abstract]- #LearnMore about the [[Kalman Filter]]
> <iframe width="560" height="315" src="https://www.youtube.com/embed/5Y-dnt2tNKY?si=WsdCB2mM8xFO6Gai" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
> 
> - - -
> 
> <iframe width="560" height="315" src="https://www.youtube.com/embed/ac4QxCK-XYg?si=7uAhMmmVoLjhf4pH" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

---

### 9. Big Picture Takeaways

- Separation principle works **theoretically**
    
- In practice:
    
    - Observers must converge fast
        
    - Controllers must respect hardware limits
        
- Control + estimation = software
    
- Plant = physics (unchanged)
    
- Advanced methods (LQR, Kalman) refine the same structure
    

*Mental Model to Keep Forever 🧠*

> **Control = what you want the system to do**  
> **Observer = figuring out what the system is actually doing**

Design them separately.  
Run them together.

---
- - - 
## I) Glue Lecture 4: Observer-Based Control in Practice (🎦 video 4.9)

> [!todo]- Glue Lecture 4
> Video: [https://youtu.be/WjP7G_6ZhdU](https://youtu.be/WjP7G_6ZhdU)
> <iframe width="560" height="315" src="https://www.youtube.com/embed/WjP7G_6ZhdU?si=ekwYeh9Lw2JMGAkq" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

**Controllability and Observability recap**:
This lecture brings together the core ideas of the module using **one complete example**, showing how:

- Stability is analyzed
    
- Controllability is checked
    
- State feedback is designed
    
- Observability is verified
    
- Observers are constructed
    
- Everything is executed together
    

---

### System Description: Robot Arm (2 joint angles)

We consider a robotic arm with two joints:
- Joint angles: $\theta_1$, $\theta_2$
- Joint velocities: $\dot{\theta}_1$, $\dot{\theta}_2$
    
![](https://lh3.googleusercontent.com/d/1tpImAmksPK0whqUlsTe7ppXT26A6BrGT)

The state vector is defined as:  
$$  
x =  
\begin{bmatrix}  
\theta_1 \  
\dot{\theta}_1 \  
\theta_2 \  
\dot{\theta}_2  
\end{bmatrix}  ^T
$$

The system dynamics are given in state-space form:  
$$  
\dot{x} = A x  
$$

The matrix $A$ is provided and defines how the angles and velocities evolve over time.

![](https://lh3.googleusercontent.com/d/1oq-WPdUHyFJJw-NR33sBw_oLtcV-zUVM)

---
### Stability of the Uncontrolled System

To determine whether the system is stable, we examine the eigenvalues of $A$.

![](https://lh3.googleusercontent.com/d/1zhqHFpwbVkaAx8ZrPtfTQBNhI5J0fZve)

All eigenvalues are found to be:  
$$  
\lambda = 0  
$$

From linear systems theory, eigenvalues at zero imply that the system is **unstable**.

Conclusion:
- The system does not stabilize itself
- Control must be introduced
    

---
### Introducing Control Inputs

We now extend the system to:  
$$  
\dot{x} = A x + B u  
$$

The control input $u$ represents actuator forces or torques.

#### First Actuation Choice

We assume we can control the **acceleration of $\theta_1$ only**.

![](https://lh3.googleusercontent.com/d/1gm7Wbk-vs_X1E66nwvntbCkya1wjCTf4)

This results in a specific $B$ matrix where $u$ affects $\ddot{\theta}_1$.

---
### Checking Controllability (First Attempt)

To determine whether this system can be controlled, we construct the **controllability matrix**:  

![](https://lh3.googleusercontent.com/d/1vu8LgjACsIIGcUDiM1r8g3Q-3u93M188)

The rank of $\Gamma$ is computed.

![](https://lh3.googleusercontent.com/d/12RLJxI62OhWz282fNrr5wFFGnrtHUA2I)

Result:
- $\text{rank}(\Gamma) = 2$
- Number of states: $n = 4$
    

Since:  
$$  
\text{rank}(\Gamma) \neq n  
$$

Conclusion:
- The system is **not controllable**
- This actuation is insufficient
    

---
### Adding More Actuators

We now assume we can control:

- $\ddot{\theta}_1$
    
- $\ddot{\theta}_2$
    

This leads to a new $B$ matrix with two inputs.

![](https://lh3.googleusercontent.com/d/1L-8aGiHwr-EN5L0LZoeJD3_yiCfkFev-)

---
### Checking Controllability (Second Attempt)

We recompute the controllability matrix with the new $B$.

![](https://lh3.googleusercontent.com/d/1aLFt2fMnHLAHj1WJoEtWbD9QRNy8isZN)

Result:

- $\text{rank}(\Gamma) = 4$
    
- Number of states: $n = 4$
    

Conclusion:
- The system is **fully controllable**
- State feedback can be designed
    ![](https://lh3.googleusercontent.com/d/1VL5I7fM_ORQM03dJZTUnyyMiOv0mD9a_)

---
### Simplifying the System (let's solve another problem)

To make manual calculations feasible, we reduce the system to a single joint:  
$$  
x =  
\begin{bmatrix}  
\theta_1 \  
\dot{\theta}_1  
\end{bmatrix}  
$$

The reduced system is still unstable.

We introduce control on acceleration:  
$$  
\dot{x} = A x + B u  
$$

This reduced system is:
- Unstable
- Controllable
    

---
### Designing State Feedback

We apply state feedback:  
$$  
u = -Kx  
$$

with:  
$$  
K = [k_1 ;; k_2]  
$$

Substituting into the dynamics:  
$$  
\dot{x} = (A - BK)x  
$$

---
### Characteristic Equation

To ensure stability, we examine:  
$$  
\det(\lambda I - (A - BK)) = 0  
$$

This produces a second-order polynomial in $\lambda$.

---
### Choosing Desired Eigenvalues

We select desired eigenvalues in the left half-plane:  
$$  
\lambda_1 = -1,\quad \lambda_2 = -2  
$$

The desired characteristic polynomial becomes:  
$$  
(\lambda + 1)(\lambda + 2)  
$$

---
### Solving for Control Gains

By matching coefficients between:

- Actual characteristic polynomial
    
- Desired polynomial
    

We solve for:  
$$  
K_1,; K_2  
$$

This guarantees that the closed-loop system is stable.

---
### The State Availability Problem

The controller assumes access to $x$.

In reality:

- The full state is **not measurable**
    
- Only certain outputs are available
    

---
### Introducing Output Measurements

We define:  
$$  
y = Cx  
$$

Assume we can measure:

- $\theta_1$
    

This leads to a specific $C$ matrix.

---
### Checking Observability

We construct the **observability matrix**:  
$$  
\Omega =  
\begin{bmatrix}  
C \  
CA  
\end{bmatrix}  
$$

Result:

- $\text{rank}(\Omega) = 2$
    
- Number of states: $n = 2$
    

Conclusion:

- The system is **observable**
    

---
### Designing an Observer

We construct a state estimator:  
$$  
\dot{\hat{x}} = A\hat{x} + Bu + L(y - C\hat{x})  
$$

Define estimation error:  
$$  
e = x - \hat{x}  
$$

Error dynamics:  
$$  
\dot{e} = (A - LC)e  
$$

---
### Observer Gain Selection

We choose $L$ such that:

- Eigenvalues of $(A - LC)$ have negative real parts
    

This ensures:  
$$  
\lim_{t \to \infty} e(t) = 0  
$$

Meaning:

- $\hat{x} \to x$
    

---
### Putting Everything Together

The full execution loop proceeds as follows:

1. Read output $y$
    
2. Compute control:  
    $$  
    u = -K\hat{x}  
    $$
    
3. Apply $u$ to the system
    
4. Update $\hat{x}$ using observer dynamics
    
5. Integrate using Euler’s method:  
    $$  
    \hat{x}_{k+1} = \hat{x}_k + \Delta t \cdot \dot{\hat{x}}_k  
    $$
    

Repeat at each time step.

![](https://lh3.googleusercontent.com/d/1ICXi7DUjJ2mE43m6y2UC-ryrD0mL99Y6)

---
### Key Takeaways: LTI Control

- Stability requires control
    
- Control requires controllability
    
- State feedback requires observability
    
- Observers reconstruct missing state
    
- Control and observation work together in execution
    
- The entire theory maps directly to code
    

---
- - - -- 
## J) Programming & Simulation (🎦 video 4.10)

Video: [https://youtu.be/euKHmKRtvik](https://youtu.be/euKHmKRtvik)
 <iframe width="560" height="315" src="https://www.youtube.com/embed/euKHmKRtvik?si=mOloYABp9wbsTl36" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
 
### Intro: Obstacle Avoidance Using Sensor Geometry and Vector Fields

This lecture introduces an obstacle avoidance controller for mobile robots.  
The goal is to allow a robot to move through an environment without colliding with obstacles, such as walls or furniture.

Unlike goal-directed controllers, this controller does not aim for a specific destination. Instead, it continuously steers the robot toward free space.

---

### High-Level Strategy for Obstacle Avoidance

The obstacle avoidance controller follows these steps:

1. Interpret each infrared (IR) distance measurement as a point in the sensor’s coordinate frame
    
2. Transform this point into the robot’s coordinate frame
    
3. Transform it again into the world coordinate frame
    
4. Compute vectors from the robot to each detected point
    
5. Sum these vectors to obtain a single avoidance direction
    
6. Use a PID controller to steer the robot toward this direction
    

The resulting motion naturally drives the robot away from nearby obstacles.

---

### Coordinate Frames Overview

To perform these transformations, multiple coordinate frames are used.

#### World Frame

- Fixed reference frame for the environment
    
- The robot pose is defined as $(x, y, \theta)$ in this frame
    
- Orientation $\theta$ is measured relative to the world $x$-axis
    

---

#### Robot Frame

- Coordinate frame attached to the robot’s center
    
- Moves and rotates with the robot
    
- The robot’s forward direction corresponds to zero angle in this frame
    

Sensor locations and orientations are known relative to this frame.

---

#### Sensor Frame

- Each IR sensor has its own coordinate frame
    
- Origin is at the sensor location
    
- $x$-axis aligns with the sensor’s measurement direction
    

A distance measurement $d_i$ is represented as a point in this frame:

$$  
\begin{bmatrix}  
d_i \  
0 \  
1  
\end{bmatrix}  
$$

---

### Transformations Between Coordinate Frames

To convert points between frames, 2D rigid-body transformations are used.

#### Homogeneous Transformation Matrix

A rotation and translation in 2D can be represented as:

$$  
R(x, y, \theta) =  
\begin{bmatrix}  
\cos\theta & -\sin\theta & x \  
\sin\theta & \cos\theta & y \  
0 & 0 & 1  
\end{bmatrix}  
$$

This matrix allows points to be rotated and translated using matrix multiplication.

---

#### Sensor Frame to Robot Frame

For each sensor $i$, the sensor pose relative to the robot is known as:

$$  
(x_{s_i}, y_{s_i}, \theta_{s_i})  
$$

The point measured by sensor $i$ in the robot frame is computed as:

$$  
\mathbf{p}_i^{robot} =  
R(x_{s_i}, y_{s_i}, \theta_{s_i})  
\begin{bmatrix}  
d_i \  
0 \  
1  
\end{bmatrix}  
$$

---

#### Robot Frame to World Frame

Using the robot pose $(x, y, \theta)$ in the world frame:

$$  
\mathbf{p}_i^{world} =  
R(x, y, \theta),  
\mathbf{p}_i^{robot}  
$$

This gives the world coordinates of the detected obstacle point.

---

### Constructing the Obstacle Avoidance Vector

Once all sensor points are expressed in the world frame:

1. Compute vectors from the robot position to each point
    
2. Weight each vector using sensor-specific gains
    
3. Sum all vectors into a single avoidance vector
    

Sensors detecting distant free space contribute larger vectors, while sensors close to obstacles contribute smaller ones.  
The summed vector therefore points toward open space.

---
### Steering the Robot Using PID Control

The direction of the summed avoidance vector defines a desired heading:

$$  
\theta_{AO} = \text{atan2}(v_y, v_x)  
$$

The controller computes the angular error:

$$  
e = \theta_{AO} - \theta  
$$

A PID controller is then used to steer the robot toward this heading, similar to the previously introduced go-to-goal controller.

---
### Controller Implementation Structure

The obstacle avoidance logic is implemented in a dedicated controller file.

Key components include:

- A function to apply sensor geometry transformations
    
- Sensor gain configuration to prioritize certain directions
    
- Vector summation logic
    
- PID-based steering control
    

All coordinate transformations occur before any control action is computed.

---
### Sensor Gain Tuning

Each sensor can be assigned a gain to influence behavior:

- Higher gain on front sensors emphasizes forward obstacle avoidance
    
- Higher gain on side sensors emphasizes lateral clearance
    

Adjusting these gains changes how the robot reacts to obstacles in different directions.

---
### Simulation Results

When executed in simulation:

- The robot continuously avoids walls and obstacles
    
- No target location is specified
    
- The robot moves indefinitely while maintaining collision-free motion
    

This behavior confirms correct implementation of the avoidance strategy.

---
### Motivation for Vector-Based Obstacle Avoidance

Although this approach may seem complex, it provides a major advantage:

Obstacle avoidance and goal-directed behavior can later be combined by **vector blending**, since both controllers output direction vectors.

This design choice simplifies the integration of multiple behaviors.

---
### Summary: Obstacle avoidance

- Obstacle avoidance is implemented using coordinate transformations and vector summation
    
- Sensor measurements are converted into world-frame points
    
- A single avoidance vector is computed and tracked using PID control
    
- The approach enables clean combination with other motion controllers
    

This concludes the obstacle avoidance controller design.

---
- - - 
## K) Hardware Notes (🎦 video 4.11)

Video: [https://youtu.be/tZvwruSaqFk](https://youtu.be/tZvwruSaqFk)
<iframe width="560" height="315" src="https://www.youtube.com/embed/tZvwruSaqFk?si=GXoIHSXkJk4OjOI_" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

- - - - 

[[Module 3 - Introduction to Linear State-Space Control Theory|🔙 Previous Part]] | [[W3 - 👨‍🏫 Lecture - Learn to use Algorithms in C (Linear and Binary Search; Selection, Bubble and Merge Sort; Recursion)|Next Part 🔜]]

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

