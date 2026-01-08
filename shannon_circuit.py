def evaluate_gate(operation, input1, input2):
    """
    Evaluate the logical operation of the gate.
    """
    if operation == "AND":
        return input1 & input2
    elif operation == "OR":
        return input1 | input2
    elif operation == "NAND":
        return ~(input1 & input2) & 1
    elif operation == "NOR":
        return ~(input1 | input2) & 1
    elif operation == "XOR":
        return input1 ^ input2
    else:
        raise ValueError(f"Unsupported gate operation: {operation}")


def compute_cycle_value(name, inputs, outputs, cycle):
    """
    Retrieve the value for a given variable or gate output at a specific cycle.
    """
    if name in inputs:
        return inputs[name][cycle]
    elif name in outputs:
        return outputs[name][cycle]
    else:
        raise ValueError(f"Unknown variable or gate: {name}")


def simulate_timing_diagram(gate_definitions, inputs, target, num_cycles):
    """
    Simulate the timing diagram for the given circuit.
    """
    # Initialize the outputs of all gates to 0 for all cycles
    outputs = {gate: [0] * num_cycles for gate in gate_definitions}

    # Process each cycle starting from cycle 1 (cycle 0 is always 0)
    for cycle in range(1, num_cycles):
        for gate_name, (operation, input1, input2) in gate_definitions.items():
            # Get the inputs for the current cycle
            value1 = compute_cycle_value(input1, inputs, outputs, cycle - 1)
            value2 = compute_cycle_value(input2, inputs, outputs, cycle - 1)

            # Compute the gate's output
            outputs[gate_name][cycle] = evaluate_gate(operation, value1, value2)

    return outputs[target]


def main():
    """
    Main function to read input, process the circuit, and output the result.
    """
    # Step 1: Read the number of gates
    num_gates = int(input())
    gate_definitions = {}

    # Step 2: Read the gate definitions
    for _ in range(num_gates):
        line = input()
        gate_name, definition = line.split("=")
        gate_name = gate_name.strip()
        operation, input1, input2 = definition.strip().split("(")[0], *definition.strip().split("(")[1][:-1].split(",")
        gate_definitions[gate_name] = (operation, input1.strip(), input2.strip())

    # Step 3: Read the number of cycles
    num_cycles = int(input())
    inputs = {}

    # Step 4: Read input variables or the target gate
    while True:
        line = input().strip()
        if line.isalpha():
            target_gate = line
            break
        else:
            parts = line.split()
            var_name = parts[0]
            inputs[var_name] = list(map(int, parts[1:]))

    # Step 5: Simulate the circuit and print the output of the target gate
    result = simulate_timing_diagram(gate_definitions, inputs, target_gate, num_cycles)
    print(" ".join(map(str, result)), end="")


if __name__ == "__main__":
    main()
