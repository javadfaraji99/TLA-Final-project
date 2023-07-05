class NPDA:
    def __init__(self, states, input_alphabet, stack_alphabet, transition_function,
                 start_state, stack_bottom_symbol, accepting_states):
        self.states = states
        self.input_alphabet = input_alphabet
        self.stack_alphabet = stack_alphabet
        self.transition_function = transition_function
        self.start_state = start_state
        self.stack_bottom_symbol = stack_bottom_symbol
        self.accepting_states = accepting_states

    def accepts(self, input_string):
        stack = [self.stack_bottom_symbol, self.start_state]
        for char in input_string:
            next_states = set()
            for state in self.states:
                if (state, char, stack[-1]) in self.transition_function:
                    next_states.add(self.transition_function[(state, char, stack[-1])][0])
            if not next_states:
                return False
            stack.pop()
            stack.extend(reversed(self.transition_function[(state, char, stack[-1])][1]))
            stack.append(next_states.pop())
        return stack[-1] in self.accepting_states

# Example usage:
# Define the NPDA
states = {'q0', 'q1', 'q2'}
input_alphabet = {'0', '1'}
stack_alphabet = {'0', '1', '$'}
transition_function = {
    ('q0', '0', '$'): ('q1', ('0', '$')),
    ('q1', '0', '0'): ('q1', ('0', '0')),
    ('q0', '1', '$'): ('q2', ('1', '$')),
    ('q2', '1', '1'): ('q2', ('1', '1')),
    ('q1', '1', '0'): ('q2', ()),
}
start_state = 'q0'
stack_bottom_symbol = '$'
accepting_states = {'q2'}
npda = NPDA(states, input_alphabet, stack_alphabet, transition_function,
            start_state, stack_bottom_symbol, accepting_states)

# Test the NPDA with an input string
input_string = '0011'
if npda.accepts(input_string):
    print(f'The NPDA accepts "{input_string}"')
else:
    print(f'The NPDA rejects "{input_string}"')