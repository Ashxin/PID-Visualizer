import numpy as np
import matplotlib.pyplot as plt

# Enable interactive mode
plt.ion()

# Simulation function
def simulate_pid(Kp, Ki, Kd):
    dt = 0.05
    time = np.arange(0, 20, dt)

    position = 0
    velocity = 0
    target = 10

    integral_error = 0
    prev_error = 0
    positions = []

    for t in time:
        error = target - position
        integral_error += error * dt
        derivative = (error - prev_error) / dt

        force = Kp*error + Ki*integral_error + Kd*derivative

        velocity += force * dt
        position += velocity * dt

        positions.append(position)
        prev_error = error

    return time, positions

# Initial PID values
Kp, Ki, Kd = 2.0, 0.5, 1.0
time, positions = simulate_pid(Kp, Ki, Kd)

# Plot
fig, ax = plt.subplots()
line, = ax.plot(time, positions)
ax.axhline(10, linestyle='--', color='r', label='Target')
ax.set_xlabel("Time")
ax.set_ylabel("Position")
ax.set_title("PID Response")
ax.legend()
ax.grid()
plt.show(block=False)

# Manual slider-like tuning
for Kp in [1, 2, 3]:
    time, positions = simulate_pid(Kp, Ki, Kd)
    line.set_ydata(positions)
    ax.set_ylim(0, max(positions)*1.1)
    plt.pause(1)  # Pause 1 second to see changes

plt.ioff()
plt.show()
