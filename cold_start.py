# @Author: Ibrahim Bashir
# @Date: 9 December 2026
# @Version: 1.0.0

"""A one-number toy of the cold-start problem from commitment tuning.

The "model" is a single number, theta. Its chance of answering correctly
is p = sigmoid(theta). Each training step nudges theta upwards by
p ** (1 - q) * (1 - p), where q is the commitment dial between 0 and 1.
The program counts how many steps it takes for p to climb from a tiny
starting value to 0.5.
"""
import argparse
import math
import sys


# Turn a probability (0 to 1) into a score on an open-ended scale.
# This is the inverse of sigmoid below.
def logit(p):
    return math.log(p / (1 - p))


# Squash any score back into a probability between 0 and 1.
def sigmoid(theta):
    return 1 / (1 + math.exp(-theta))


# How far one training step moves theta.
# At q = 0 the nudge is p * (1 - p): the plain reinforcement learning signal,
# which is almost zero when p is tiny. At q = 1 it is (1 - p): the signal
# from directly maximising the chance of the right answer, which stays large.
def nudge(p, q):
    return p ** (1 - q) * (1 - p)



# Safety limit so a bad setting cannot make the loop run forever.
MAX_STEPS = 5_000_000


# Count the training steps until the success chance reaches the target.
# Returns None if it does not get there within MAX_STEPS.
def steps_to_escape(q, p_start=1e-6, target=0.5):
    theta = logit(p_start)
    p = p_start
    steps = 0
    while p < target:
        if steps >= MAX_STEPS:
            return None
        theta = theta + nudge(p, q)
        p = sigmoid(theta)
        steps = steps + 1
    return steps



# The smallest starting chance we accept, so the maths stays accurate.
SMALLEST_START = 1e-9


# Read the settings typed on the command line and reject values that make no sense.
def read_settings():
    parser = argparse.ArgumentParser(description="Count cold-start escape steps for several q values.")
    parser.add_argument("--start", type=float, default=1e-6,
                        help="starting success chance, for example 0.000001")
    parser.add_argument("--q", type=float, nargs="+", default=[0.0, 0.5, 0.75, 1.0],
                        help="one or more commitment values between 0 and 1")
    settings = parser.parse_args()

    # Stop with a clear message if a value is outside the range that makes sense.
    if not (SMALLEST_START <= settings.start < 0.5):
        parser.error(f"--start must be at least {SMALLEST_START} and below 0.5, you gave {settings.start}")
    for q in settings.q:
        if not (0 <= q <= 1):
            parser.error(f"every --q value must be between 0 and 1, you gave {q}")
    return settings

# When running as the .exe, wait for Enter so a double-clicked window stays
# open long enough to read. Started with python, or with no keyboard attached
# (for example when output goes to a file), it closes straight away.
def wait_before_closing():
    running_as_exe = getattr(sys, "frozen", False)
    has_keyboard = sys.stdin is not None and sys.stdin.isatty()
    if running_as_exe and has_keyboard:
        # Windows sometimes reports a keyboard when there is none; if nothing
        # can be read, just close instead of crashing.
        try:
            input("\nPress Enter to close...")
        except EOFError:
            pass




# Run the experiment for each q and print one line per result.
def main():
    settings = read_settings()
    print(f"Starting success chance: {settings.start}")
    print(f"{'q':>6}  {'steps to reach 0.5':>20}")
    for q in settings.q:
        steps = steps_to_escape(q, p_start=settings.start)
        if steps is None:
            result = f"more than {MAX_STEPS:,}"
        else:
            result = f"{steps:,}"
        print(f"{q:>6}  {result:>20}")


# Only run main() when this file is started directly, not when a test imports it.
if __name__ == "__main__":
    main()
    wait_before_closing()