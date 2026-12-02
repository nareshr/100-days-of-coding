import numbers


class Interpreter:
    def __init__(self):
        self.stack = []

    def LOAD_VALUE(self, value):
        self.stack.append(value)

    def PRINT_ANSWER(self):
        answer = self.stack.pop()
        print(answer)

    def ADD_TWO_VALUES(self):
        first_value = self.stack.pop()
        second_value = self.stack.pop()
        total = first_value + second_value
        self.stack.append(total)

    def run_code(self, what_to_execute):
        instructions = what_to_execute["instructions"]
        numbers = what_to_execute["numbers"]    
        for instruction in instructions:
            operation = instruction[0]
            argument = instruction[1] if len(instruction) > 1 else None


            if operation == "LOAD_VALUE":
                self.LOAD_VALUE(argument)
            elif operation == "PRINT_ANSWER":
                self.PRINT_ANSWER()
            elif operation == "ADD_TWO_VALUES":
                self.ADD_TWO_VALUES()
            else:
                raise ValueError(f"Unknown operation: {operation}")


what_to_execute = { "instructions": [
    ("LOAD_VALUE", 1),
    ("LOAD_VALUE", 2),  
    ("ADD_TWO_VALUES", None),
    ("PRINT_ANSWER",None)
], "numbers": [1,2] }


interpreter = Interpreter()
interpreter.run_code(what_to_execute)