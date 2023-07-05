def convert_to_cfg(states, input_alphabet, stack_alphabet, final_states, num_transitions, transitions):
    cfg = ""

    # Start symbol and final symbol
    start_symbol = "<start_state>"
    final_symbol = "<final_state>"
    cfg += f"S -> {start_symbol} S {final_symbol}\n"
    cfg += f"{start_symbol} -> {states[0]}\n"
    cfg += f"{final_symbol} -> {final_states[0]}\n"

    # Process transitions
    for i in range(num_transitions):
        transition = transitions[i].replace("(", "").replace(")", "").replace(",", "").split()
        state_1, input_symbol, pop_symbol, push_symbol, state_2 = transition

        # Production rule
        production_rule = f"{state_1} -> {input_symbol}{pop_symbol}{state_2}{push_symbol}"
        cfg += f"{production_rule}\n"

    return cfg


# Get input from the user
states = input("Set of states: ").replace("{", "").replace("}", "").split(",")
input_alphabet = input("Set of input alphabet for the PDA: ").replace("{", "").replace("}", "").split(",")
stack_alphabet = input("Set of stack alphabet: ").replace("{", "").replace("}", "").split(",")
final_states = input("Set of final states: ").replace("{", "").replace("}", "").split(",")
num_transitions = int(input("Number of transitions: "))

transitions = []
for i in range(num_transitions):
    transition = input(f"Transition {i+1}: ")
    transitions.append(transition)

desired_string = input("Desired string: ")

# Convert to CFG
equivalent_cfg = convert_to_cfg(states, input_alphabet, stack_alphabet, final_states, num_transitions, transitions)

# Display the equivalent CFG
print("Equivalent CFG:")
print(equivalent_cfg)
