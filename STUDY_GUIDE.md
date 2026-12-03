# How to Use This Repository

This guide explains how to turn the roadmap into actual programming ability.

## The five-step learning loop

1. **Preview:** read the lesson headings and write down what you expect the code to do.
2. **Type:** type the example yourself. Avoid copy-paste for the first pass.
3. **Predict:** before running it, predict the output and explain your reasoning.
4. **Experiment:** change inputs, values, and edge cases. Intentionally make a small mistake and observe the error.
5. **Rebuild:** close the lesson and recreate the important part from memory.

## How to approach a new concept

For each concept, answer these questions in your own words:

- What problem does this feature solve?
- What is the smallest example that demonstrates it?
- What are two common mistakes?
- When would I use it in a real project?
- Can I explain it without reading the notes?

## Debugging checklist

When code does not work:

1. Read the final line of the traceback first; it usually names the exception.
2. Read the traceback upward to find the line in your code.
3. Check spelling, indentation, brackets, quotes and variable names.
4. Print or inspect the values immediately before the failing line.
5. Reduce the problem to the smallest reproducible example.
6. Check the official documentation for unfamiliar behaviour.
7. After fixing it, write down what caused the issue in `TIL.md`.

## Project workflow

1. Write down the problem in one sentence.
2. List the features the first version must have.
3. Sketch the data you need to store.
4. Break the work into small functions.
5. Build one feature at a time.
6. Test normal inputs, invalid inputs and edge cases.
7. Refactor only after the working version is understandable.
8. Add a README explaining installation, usage and limitations.

## Definition of done

A project is not finished merely because it runs once. A good beginner project should:

- [ ] Solve the stated problem.
- [ ] Handle expected invalid input.
- [ ] Use clear names and small functions.
- [ ] Avoid duplicated logic where a helper function makes sense.
- [ ] Include a few tests or a manual test checklist.
- [ ] Explain how to run it.
- [ ] Mention known limitations honestly.

## When to move on

Move on when you can solve a small problem using the topic without following a tutorial line by line. You do not need to memorise every method. You do need to know how to find the right documentation and understand the example you use.

## Keep your learning notes useful

Use `TIL.md` for short discoveries, not copied textbook chapters. A good entry includes:

- Date and topic
- One idea you understood
- One mistake you made
- A tiny code example
- One question to revisit
