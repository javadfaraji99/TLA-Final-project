def is_accepted(states, final_states, transitions, input_string):
    stack = ['$']
    current_state = states[0]
    char_index = 0
    transition_index = 0
    for char in input_string:
        valid_transition = False
        for transition in transitions:
            state, input_symbol, pop_symbol, push_symbol, next_state = transition
            if state == current_state and input_symbol == char and pop_symbol == stack[-1]:
                stack.pop()
                if push_symbol != '#':
                    stack.append(push_symbol)
                current_state = next_state
                valid_transition = True
                break

        if not valid_transition:
            return False

    return current_state in final_states and len(stack) == 1 and stack[-1] == '$'

# Get input from the user
states = input().replace('{','').replace('}','').split(',')
input_alphabet = input().replace('{','').replace('}','').split(',')
stack_alphabet = input().replace('{','').replace('}','').split(',')
final_states = input().replace('{','').replace('}','').split(',')
num_transitions = int(input())

transitions = []

for i in range(num_transitions):
    transition = input().replace('(','').replace(')','').split(',')

    transitions.append(transition)

input_string = input()

# Check if the string is accepted
if is_accepted(states, final_states, transitions, input_string):
    print("Accepted")
else:
    print("Rejected")


