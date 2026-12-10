import streamlit as st

st.title('Mathematical Sequence Generator')

n = st.number_input(
    'Enter Number / Terms (N):',
    min_value=1,
    max_value=50,
    value=5
)

tab1, tab2 = st.tabs(['Factorial', 'Fibonacci Series'])

with tab1:
    fact = 1
    for i in range(1, n + 1):
        fact *= i

    st.metric(f'Factorial of {n}', f'{fact:,}')

with tab2:
    fib = [0, 1]

    while len(fib) < n:
        fib.append(fib[-1] + fib[-2])

    st.write(f'First {n} terms of Fibonacci series:')
    st.write(fib[:n])