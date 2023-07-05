
def convert_to_chomsky(rules):

    # Step 1: Eliminate all non-productive symbols.
    productive_symbols = set()
    for rule in rules:
        if len(rule[1]) == 1 and ((not rule[1].isupper()) or rule[1] == '#'): # a, b, or c, ...
            productive_symbols.add(rule[0])
    new_rules = []
    rules_copy = rules
    while True:
        a = len(new_rules)
        for rule in rules_copy:
            if all(((symbol in productive_symbols) or (not symbol.isupper()) or symbol == '#') for symbol in rule[1]):
                new_rules.append(rule)
                productive_symbols.add(rule[0])
        if a == len(new_rules):
            break
        rules_copy = list(set(rules_copy) - set(new_rules))  # just rules that are not in new_rules should be tested
    rules = new_rules

    # Step 2: Eliminate all epsilon productions.
    S_is_lambda = 0
    while True:
        epsilon_symbols = set()
        for rule in rules:
            if rule[1] == '#':
                epsilon_symbols.add(rule[0])
                if rule[0] == 'S':
                    S_is_lambda = 1

        if not epsilon_symbols: # set is empty
            break

        new_rules = []
        for rule in rules:
            if len(rule[1]) > 1:
                new_rules.append(rule)
            if len(rule[1]) == 1  and rule[1] != '#':
                new_rules.append(rule)
                if rule[1] in epsilon_symbols:
                    new_rules.append((rule[0], '#'))
                continue
            for i in range(len(rule[1])):
                if rule[1][i] in epsilon_symbols:
                    new_rules.append((rule[0], rule[1][:i] + rule[1][i + 1:]))

        rules = new_rules

    # Step 3: Eliminate all unit productions.
    while True:

        unit_rule = '0'
        for rule in rules:
            if len(rule[1]) == 1 and rule[1].isupper():
                unit_rule = rule
                break
        if unit_rule == '0':
            break

        for rule in rules:
            if len(rule[1]) > 1:
                for i in range(len(rule[1])):
                    if rule[1][i] == unit_rule[0]:
                        rules.append((rule[0], rule[1][:i] + unit_rule[1] + rule[1][i + 1:]))
            else:
                if rule[1].isupper() and unit_rule[0] == rule[1]:
                    rules.append((rule[0], unit_rule[1]))

        rules = [rule for rule in rules if ((rule != unit_rule) and rule[0] != rule[1])]

    # Step 5: Convert all remaining rules to Chomsky normal form.
    next_terminal = 191  # ASCII code for SOH
    terminal_symbols_with_variables = dict()
    nonterminal_symbols = dict()
    new_rules = []
    r = ''
    for rule in rules:
        if len(rule[1]) == 1:
            new_rules.append(rule)
        elif len(rule[1]) == 2:
            if rule[1][0].isupper() and rule[1][1].isupper():
                new_rules.append(rule)
            elif rule[1][0].isupper() and (not rule[1][1].isupper()):
                if rule[1][1] in terminal_symbols_with_variables:
                    new_rules.append((rule[0] , rule[1][0] + terminal_symbols_with_variables[rule[1][1]]))
                else:
                    terminal_symbols_with_variables[rule[1][1]] = chr(next_terminal)
                    new_rules.append((rule[0], rule[1][0] + terminal_symbols_with_variables[rule[1][1]]))
                    next_terminal += 1
                    new_rules.append((terminal_symbols_with_variables[rule[1][1]] , rule[1][1]))

            elif (not rule[1][0].isupper()) and rule[1][1].isupper():
                if rule[1][0] in terminal_symbols_with_variables:
                    new_rules.append((rule[0] , terminal_symbols_with_variables[rule[1][0]] + rule[1][1]))
                else:
                    terminal_symbols_with_variables[rule[1][0]] = chr(next_terminal)
                    new_rules.append((rule[0] , terminal_symbols_with_variables[rule[1][0]] + rule[1][1]))
                    next_terminal += 1
                    new_rules.append((terminal_symbols_with_variables[rule[1][0]], rule[1][0]))
            else:
                if rule[1][0] in terminal_symbols_with_variables and rule[1][1] in terminal_symbols_with_variables:
                    new_rules.append((rule[0] , terminal_symbols_with_variables[rule[1][0]] + terminal_symbols_with_variables[rule[1][1]]))
                elif rule[1][0] in terminal_symbols_with_variables and rule[1][1] not in terminal_symbols_with_variables:
                    terminal_symbols_with_variables[rule[1][1]] = chr(next_terminal)
                    new_rules.append((rule[0], terminal_symbols_with_variables[rule[1][0]] + terminal_symbols_with_variables[rule[1][1]]))
                    next_terminal += 1
                    new_rules.append((terminal_symbols_with_variables[rule[1][1]], rule[1][1]))
                elif rule[1][0] not in terminal_symbols_with_variables and rule[1][1] in terminal_symbols_with_variables:
                    terminal_symbols_with_variables[rule[1][0]] = chr(next_terminal)
                    new_rules.append((rule[0], terminal_symbols_with_variables[rule[1][0]] + terminal_symbols_with_variables[rule[1][1]]))
                    next_terminal += 1
                    new_rules.append((terminal_symbols_with_variables[rule[1][0]], rule[1][0]))
                else:
                    terminal_symbols_with_variables[rule[1][0]] = chr(next_terminal)
                    next_terminal += 1
                    if (rule[1][0] == rule[1][1]):
                        new_rules.append((rule[0],
                        terminal_symbols_with_variables[rule[1][0]] + terminal_symbols_with_variables[rule[1][0]]))
                        new_rules.append((terminal_symbols_with_variables[rule[1][0]], rule[1][0]))
                    else:
                        terminal_symbols_with_variables[rule[1][1]] = chr(next_terminal)
                        next_terminal += 1
                        new_rules.append((rule[0], terminal_symbols_with_variables[rule[1][0]] + terminal_symbols_with_variables[rule[1][1]]))
                        new_rules.append((terminal_symbols_with_variables[rule[1][1]], rule[1][1]))
                        new_rules.append((terminal_symbols_with_variables[rule[1][0]], rule[1][0]))
        else:
            rule_1 = ''
            for char in rule[1]:
                if (not char.isupper()):
                    if char in terminal_symbols_with_variables:
                        rule_1 += terminal_symbols_with_variables[char]
                    else:
                        terminal_symbols_with_variables[char] = chr(next_terminal)
                        next_terminal += 1
                        rule_1 += terminal_symbols_with_variables[char]
                        new_rules.append((terminal_symbols_with_variables[char], char))
                else:
                    rule_1 += char
            while (len(rule_1) > 2):
                r = rule_1[0] + rule_1[1]
                if r not in nonterminal_symbols:
                    nonterminal_symbols[r] = chr(next_terminal)
                    next_terminal += 1
                    new_rules.append((nonterminal_symbols[r] , r))
                    rule_1 = nonterminal_symbols[r] + rule_1[2:]
                else:
                    rule_1 = nonterminal_symbols[r] + rule_1[2:]
                if len(rule_1) == 2:
                    new_rules.append((rule[0],rule_1))

    rules = new_rules

    # Return the resulting rules.
    if S_is_lambda == 1:
        rules.append(('S', '#'))

    return rules


def cyk_algorithm(rules, input_string):
    # Create a dictionary to store the possible nonterminal symbols for each substring.
    if input_string == '#' and (('S', '#') in rules):
        return 'Accepted'

    n = len(input_string)
    possibles = {}
    for i in range(n):
        for rule in rules:
            if rule[1] == input_string[i]:
                possibles[(i, i)] = possibles.get((i, i), set())
                possibles[(i, i)].add(rule[0])
    for k in range(2, n + 1):
        for i in range(n - k + 1):
            j = i + k - 1
            for l in range(i, j):
                for rule in rules:
                    if rule[1][0] in possibles.get((i, l), set()) and rule[1][1] in possibles.get((l + 1, j), set()):
                        possibles[(i, j)] = possibles.get((i, j), set())
                        possibles[(i, j)].add(rule[0])

    # Check if the start symbol is in the possible nonterminal symbols for the entire string.
    if 'S' in possibles.get((0, n - 1), set()):
        return 'Accepted'
    else:
        return 'Rejected'


# Get the number of rules and the rules themselves from the user.
n = int(input())
rules = []
start_point = ''
x = 0
for i in range(n):
    rule_str = input().strip()

    lhs, rhs = rule_str.split('->')

    if (i == 0):
        if lhs != '<S>':
            start_point = lhs[1]
            x = 1
    if (x == 1):
        rhs = rhs.split('|')
        lhs = lhs.replace('<','').replace('>','').replace(start_point,'S').strip()
        for r in rhs:
            rules.extend([(lhs, r.replace('<','').replace('>','').replace(start_point,'S').strip())])
    else:
        rhs = rhs.split('|')
        lhs = lhs.replace('<','').replace('>','').strip()
        for r in rhs:
            rules.extend([(lhs, r.replace('<','').replace('>','').strip())])

# Convert the rules to Chomsky normal form.
rules = convert_to_chomsky(rules)

# Get the input string from the user and check if it is accepted by the grammar.
input_string = input().strip()
result = cyk_algorithm(rules, input_string)
print(result)