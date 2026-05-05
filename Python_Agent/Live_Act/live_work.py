import time
import sys
import itertools
import threading
from typing import Optional, Callable

class LiveWork:
    def __init__(self):
        self.is_thinking = False
        self.think_thread = None
    
    def _think_animation(self, message: str = "Thinking", dots: int = 3):
        """Display thinking animation with dots"""
        animation = itertools.cycle([".", "..", "...", "...."])
        while self.is_thinking:
            sys.stdout.write(f"\r{message}{next(animation)}")
            sys.stdout.flush()
            time.sleep(0.5)
        # Clear the line after thinking stops
        sys.stdout.write("\r" + " " * (len(message) + 4) + "\r")
        sys.stdout.flush()
    
    def start_thinking(self, message: str = "Thinking", dots: int = 3):
        """Start the thinking animation in a separate thread"""
        if not self.is_thinking:
            self.is_thinking = True
            self.think_thread = threading.Thread(target=self._think_animation, args=(message, dots))
            self.think_thread.daemon = True
            self.think_thread.start()
    
    def stop_thinking(self):
        """Stop the thinking animation"""
        self.is_thinking = False
        if self.think_thread:
            self.think_thread.join(timeout=1)
    
    def work_with_thinking(self, task_func: Callable, *args, **kwargs):
        """Run a task function with thinking animation"""
        self.start_thinking()
        try:
            result = task_func(*args, **kwargs)
            return result
        finally:
            self.stop_thinking()
    
    def simulate_work(self, duration: float = 2.0, message: str = "Processing"):
        """Simulate work with thinking animation for a given duration"""
        self.start_thinking(message)
        time.sleep(duration)
        result = f"Completed {message} after {duration} seconds"
        self.stop_thinking()
        return result

def demo_live_work():
    """Demo the live work functionality"""
    live_work = LiveWork()
    
    # Example 1: Simulate work
    print("Starting work simulation...")
    result = live_work.simulate_work(3.0, "Analyzing data")
    print(result)
    
    # Example 2: Work with a custom function
    def complex_calculation():
        time.sleep(2)
        return sum(range(1000000))
    
    print("\nStarting complex calculation...")
    result = live_work.work_with_thinking(complex_calculation)
    print(f"Calculation result: {result}")

if __name__ == "__main__":
    demo_live_work()