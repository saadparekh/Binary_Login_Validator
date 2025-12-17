import time
from datetime import datetime

class MealyMachine:
    def __init__(self):
        self.buffer = ""

    def reset(self):
        self.buffer = ""

    def process_bit(self, bit, locked=False):
        if locked:
            return []

        self.buffer += bit
        outputs = []

        if self.buffer.endswith("101"):
            outputs.append("Suspicious pattern 101 detected")

        if len(self.buffer) >= 4:
            last4 = self.buffer[-4:]
            if last4 in ("0101", "1010"):
                outputs.append("Alternation pattern detected")

        parity = "Even" if self.buffer.count("1") % 2 == 0 else "Odd"
        outputs.append(f"Parity: {parity}")

        return outputs


class MooreMachine:
    def __init__(self, correct_password):
        self.correct_password = correct_password
        self.invalid_count = 0
        self.locked = False
        self.lock_time = None
        self.LOCK_DURATION = 10
        self.history = []
        self.attempt_no = 0

    def _time(self):
        return datetime.now().strftime("%I:%M:%S %p")

    def _check_unlock(self):
        if self.locked and time.time() - self.lock_time >= self.LOCK_DURATION:
            self.locked = False
            self.invalid_count = 0
            self.lock_time = None

    def check_password(self, input_seq):
        self._check_unlock()

        if self.locked:
            return "SYSTEM LOCKED"

        if input_seq == self.correct_password:
            self.invalid_count = 0
            self.attempt_no += 1
            self.history.append({
                "no": self.attempt_no,
                "input": input_seq,
                "output": "LOGIN SUCCESS",
                "time": self._time()
            })
            return "LOGIN SUCCESS"

        self.invalid_count += 1
        msg = f"INVALID ATTEMPT {self.invalid_count}"
        if self.invalid_count >= 4:
            self.locked = True
            self.lock_time = time.time()
            msg = "SYSTEM LOCKED (10s)"

        self.attempt_no += 1
        self.history.append({
            "no": self.attempt_no,
            "input": input_seq,
            "output": msg,
            "time": self._time()
        })

        return msg

    def clear_history(self):
        self.history = []
        self.invalid_count = 0
        self.locked = False
        self.lock_time = None
        self.attempt_no = 0
