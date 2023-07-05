# Final-project
A project for Theory Of Languages And Automata Course. My job was checking a string if it is accepted by a context-free grammar or no. I did this in main.py.
At first I coverted the grammar to its chomsky normal form, then using cyk algorithm, I checked the acceptance of the string.
This is the sample test.
input:
3
/<S/> -/> a/<S/>b | a/<A> | b<B>
<A> -> a<A> | #
<B> -> b<B> | #
aaab

output:
Accepted
