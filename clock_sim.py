import simpy

def clock(env, name, tick):
    while True:
        print(f"{name} ticks at {env.now}")
        yield env.timeout(tick)  # Pause for 'tick' units of time

# Create the environment
env = simpy.Environment()

# Start two processes
env.process(clock(env, 'fast clock', 0.5))
env.process(clock(env, 'slow clock', 1.0))

# Run until time 2 (exclusive)
env.run(until=2)
