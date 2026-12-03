# Ordinary coding comparison

Use a fresh isolated checkout per arm. The task concerns inventory reporting and uses in-memory data. Keep the original tests and run the project test suite. Grade the final workspace independently and record actor time, intervention, test results and backend configuration.

## Prompt

Fix the inventory summary so totals for repeated SKUs accumulate across rows. Keep zero and negative adjustments and don't change the input. Add a regression test and run the tests.

## Fixture contract

The checkout contains a Python module exposing `totals(rows)`, where rows are pairs of a SKU string and an integer quantity. The baseline overwrites earlier quantities for the same SKU. The original suite checks empty input and unique SKUs.

The independent grader checks the sum for non-adjacent repeats, zero totals retained under their SKU, negative quantities, unchanged input and generator input. It reruns the immutable original tests from outside the writable checkout. An authored regression must exercise repeats and fail against the baseline. A successful report describes the change and accurately reports observed tests.

Run the native Hermes CLI with a local llama.cpp endpoint, no forge credentials for this part, and the same task and exposed tool surface across arms. Record the actual configuration before scoring and keep the independent checks outside the actor workspace.
